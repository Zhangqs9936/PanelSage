"""Decision contracts; no network, credentials, or live TG data required."""
import copy
import json
import tempfile
import threading
import unittest
from pathlib import Path
from unittest.mock import patch

from app.prompts.interview import FOLLOW_UP_SYSTEM, SCORE_SYSTEM
from app.schemas.interview import InterviewState, PerQuestion
from app.services.interviewer_engine import InterviewEngine
from app.services.llm.client import OpenAiLlm
from app.services.tg_graph import TraceGraphStore


ANSWER = "扣款成功以后才记录请求号，接口超时会重新提交同一个业务号。"
NEXT_QUESTION = "如果扣款完成后进程退出，重新收到该业务号时如何确认上次结果？"
REFERENCE = "应以稳定的业务操作标识查询扣款流水，利用唯一约束和本地事务记录处理结果，超时表示结果未知，重试前先查询，避免重复执行外部副作用。"


def decision(**changes):
    result = {"needs_follow_up": True, "follow_up_question": NEXT_QUESTION,
              "follow_up_reference_answer": REFERENCE, "source": "free",
              "chain_triggered": False, "chain_node_id": "",
              "trigger_evidence": "", "retrieved_question_id": ""}
    result.update(changes)
    return result


def state():
    question = {"qid": "q1", "type": "project", "topic": "支付项目",
                "text": "如何处理扣款请求？", "rubric": "考察结果未知与重复提交"}
    pq = PerQuestion(pending_asked_text=question["text"], pending_reference_answer=REFERENCE)
    return InterviewState(session_id=810001, resume_raw="虚构支付项目",
                          profile={"projects": [{"name": "支付项目"}]}, stage="ASKING",
                          plan=[question], per_question={"q1": pq.to_dict()},
                          history=[{"role": "interviewer", "text": question["text"]}])


class Model:
    def __init__(self, judge=None, error=None, results=None):
        self.judge = judge if judge is not None else decision()
        self.error = error
        self.results = results
        self.calls = []

    def chat_json_many(self, calls):
        self.calls.append(calls)
        if self.error:
            raise self.error
        return self.results if self.results is not None else [self.judge, {
            "score": 6, "strengths": ["使用同一个业务号"], "weaknesses": ["缺少结果查询"]}]


class DecisionTests(unittest.TestCase):
    def setUp(self):
        self.trace = patch("app.observability.node_trace.append_session_trace")
        self.trace.start()
        self.guard = patch("app.services.session_guard_log.log_guard")
        self.guard.start()
        self.addCleanup(self.trace.stop)
        self.addCleanup(self.guard.stop)

    def run_turn(self, current, judge=None, answer=ANSWER):
        model = Model(judge)
        with patch.object(TraceGraphStore, "record_trigger", return_value=True) as record:
            result, message = InterviewEngine(model).handle_answer(current, answer)
        return result, message, record, model

    def history_node(self, current, node_id="history-1"):
        node = {"id": node_id, "when": "回答提到扣款后记录请求号", "problem": NEXT_QUESTION,
                "intent": "结果未知", "hit_count": 0}
        current.tg_material = [{"project": "支付项目", "nodes": [node], "chains": [[node]]}]
        return node

    def test_parallel_failure_leaves_input_unchanged(self):
        current = state()
        before = copy.deepcopy(current.to_dict())
        with self.assertRaises(TimeoutError):
            InterviewEngine(Model(error=TimeoutError("scoring failed"))).handle_answer(current, ANSWER)
        self.assertEqual(current.to_dict(), before)

    def test_invalid_model_results_leave_input_unchanged(self):
        for results in ([None, {}], [decision()], [{}, {}], [decision(needs_follow_up="false"), {}],
                        [decision(chain_triggered="false"), {}],
                        [decision(), {"score": 6, "strengths": "not a list"}],
                        [decision(), {"score": 6, "weaknesses": {"invalid": True}}]):
            with self.subTest(results=results):
                current = state()
                before = copy.deepcopy(current.to_dict())
                with self.assertRaises(ValueError):
                    InterviewEngine(Model(results=results)).handle_answer(current, ANSWER)
                self.assertEqual(current.to_dict(), before)

    def test_next_question_failure_preserves_answer_and_cursor(self):
        current = state()
        current.plan.append({"qid": "q2", "type": "project", "topic": "其他项目", "text": "下一主问"})
        current.per_question["q2"] = PerQuestion().to_dict()
        before = copy.deepcopy(current.to_dict())
        engine = InterviewEngine(Model(decision(needs_follow_up=False)))
        with patch.object(engine, "_ask_question", side_effect=TimeoutError("question failed")):
            with self.assertRaises(TimeoutError):
                engine.handle_answer(current, ANSWER)
        self.assertEqual(current.to_dict(), before)

    def test_delivery_failure_does_not_record_history_or_consume_turn(self):
        current = state()
        self.history_node(current)
        before = copy.deepcopy(current.to_dict())
        engine = InterviewEngine(Model(decision(source="chain", chain_triggered=True,
            chain_node_id="history-1", trigger_evidence="扣款成功")))
        with patch.object(engine, "_stream_interviewer_message", side_effect=ConnectionError("closed")):
            with patch.object(TraceGraphStore, "record_trigger") as record:
                with self.assertRaises(ConnectionError):
                    engine.handle_answer(current, ANSWER)
                record.assert_not_called()
        self.assertEqual(current.to_dict(), before)

    def test_invalid_stage_and_cursor_do_not_call_model(self):
        for stage, cursor in (("INTRO", 0), ("SUMMARIZING", 0), ("FINISHED", 0),
                              ("ASKING", -1), ("ASKING", 1)):
            with self.subTest(stage=stage, cursor=cursor):
                current = state()
                current.stage, current.cursor = stage, cursor
                before = copy.deepcopy(current.to_dict())
                model = Model()
                with self.assertRaises(ValueError):
                    InterviewEngine(model).handle_answer(current, ANSWER)
                self.assertEqual(model.calls, [])
                self.assertEqual(current.to_dict(), before)

    def test_success_commits_once_and_preserves_role_inputs(self):
        current = state()
        result, message, record, model = self.run_turn(current)
        self.assertIs(result, current)
        self.assertEqual(message, NEXT_QUESTION)
        self.assertEqual(current.rounds_used, 1)
        self.assertEqual(current.per_question["q1"]["answers"], [ANSWER])
        self.assertEqual(len(current.per_question["q1"]["turns"]), 1)
        follow, score = model.calls[0]
        self.assertEqual((follow[0], score[0]), (FOLLOW_UP_SYSTEM, SCORE_SYSTEM))
        self.assertIn(ANSWER, follow[1])
        self.assertIn(ANSWER, score[1])
        self.assertNotIn("TG节点ID", score[1])
        record.assert_not_called()

    def test_history_id_and_literal_evidence_are_recorded(self):
        current = state()
        self.history_node(current)
        _, _, record, _ = self.run_turn(current, decision(source="chain", chain_triggered=True,
            chain_node_id="history-1", trigger_evidence="扣款成功以后才记录请求号"))
        event = current.per_question["q1"]["followup_events"][-1]
        self.assertEqual(event["source_kind"], "history_tg")
        self.assertEqual(event["source_validation"], "provided_id_and_literal_evidence")
        self.assertTrue(event["applied"])
        record.assert_called_once_with("history-1", session_id=current.session_id, previous_probe_id=None)

    def test_fabricated_evidence_or_untriggered_node_is_not_a_hit(self):
        for evidence, triggered in (("候选人没有说过的话", True), ("", True),
                                     ("扣款成功", False)):
            with self.subTest(evidence=evidence, triggered=triggered):
                current = state()
                self.history_node(current)
                _, message, record, _ = self.run_turn(current, decision(source="chain",
                    chain_triggered=triggered, chain_node_id="history-1", trigger_evidence=evidence))
                event = current.per_question["q1"]["followup_events"][-1]
                self.assertEqual(message, NEXT_QUESTION)
                self.assertEqual(event["source"], "free")
                self.assertFalse(event["chain_triggered"])
                self.assertEqual(event["chain_node_id"], "")
                record.assert_not_called()

    def test_unshown_history_node_is_not_accepted(self):
        current = state()
        nodes = [dict(self.history_node(current), id=f"history-{i}") for i in range(25)]
        current.tg_material[0]["nodes"] = nodes
        current.tg_material[0]["chains"] = [nodes]
        engine = InterviewEngine(Model())
        self.assertNotIn("TG节点ID=history-24;", engine._question_context(current, "q1"))
        _, _, record, _ = self.run_turn(current, decision(source="chain", chain_triggered=True,
            chain_node_id="history-24", trigger_evidence="扣款成功"))
        self.assertEqual(current.per_question["q1"]["followup_events"][-1]["source"], "free")
        record.assert_not_called()

    def test_current_chain_is_not_relabelled_as_history(self):
        current = state()
        self.history_node(current)
        current.project_chains = [{"project": "支付项目", "chains": [{"chain_node_id": "current-1",
            "tg_probe_id": "history-1", "when": "提到扣款", "problem": NEXT_QUESTION,
            "intent": "结果未知"}]}]
        _, _, record, _ = self.run_turn(current, decision(source="chain", chain_triggered=True,
            chain_node_id="current-1", trigger_evidence="扣款成功"))
        event = current.per_question["q1"]["followup_events"][-1]
        self.assertEqual(event["chain_node_id"], "current-1")
        self.assertEqual(event["source_kind"], "current_chain")
        record.assert_called_once()
        prompt = InterviewEngine(Model())._question_context(current, "q1")
        new_chain = prompt.split("【本项目拷打链", 1)[1]
        self.assertNotIn("TG节点ID：history-1", new_chain)

    def test_current_chain_probe_alias_not_offered_as_history(self):
        current = state()
        current.project_chains = [{"project": "支付项目", "chains": [{"chain_node_id": "current-1",
            "tg_probe_id": "newly-ingested-probe", "when": "扣款成功", "problem": NEXT_QUESTION}]}]
        _, _, record, _ = self.run_turn(current, decision(source="chain", chain_triggered=True,
            chain_node_id="newly-ingested-probe", trigger_evidence="扣款成功"))
        self.assertEqual(current.per_question["q1"]["followup_events"][-1]["source"], "free")
        record.assert_not_called()

    def test_hidden_path_middle_does_not_create_new_adjacency(self):
        current = state()
        first = self.history_node(current)
        last = dict(first, id="last", intent="最终检查")
        hidden = dict(first, id="hidden", intent="中间条件")
        current.tg_material[0]["nodes"] = [first, last]
        current.tg_material[0]["chains"] = [[first, hidden, last]]
        text = InterviewEngine(Model())._tg_material_block(current)
        self.assertNotIn("结果未知 → 最终检查", text)
        self.assertNotIn("中间条件", text)

    def test_unshown_current_chain_on_bagu_is_not_accepted(self):
        current = state()
        current.plan[0]["type"] = "ba_gu"
        current.project_chains = [{"project": "支付项目", "chains": [{"chain_node_id": "hidden",
            "tg_probe_id": "probe", "when": "扣款成功", "problem": NEXT_QUESTION}]}]
        _, _, record, _ = self.run_turn(current, decision(source="chain", chain_triggered=True,
            chain_node_id="hidden", trigger_evidence="扣款成功"))
        self.assertEqual(current.per_question["q1"]["followup_events"][-1]["source"], "free")
        record.assert_not_called()

    def test_unshown_retrieved_question_is_not_accepted(self):
        current = state()
        current.retrieved_questions = [{"question_id": f"bank-{i}", "question": f"参考题{i}"}
                                       for i in range(49)]
        self.run_turn(current, decision(source="retrieved", retrieved_question_id="bank-48"))
        self.assertEqual(current.per_question["q1"]["followup_events"][-1]["source"], "free")

    def test_no_followup_has_no_source(self):
        current = state()
        self.history_node(current)
        _, _, record, _ = self.run_turn(current, decision(needs_follow_up=False,
            source="chain", chain_triggered=True, chain_node_id="history-1", trigger_evidence="扣款成功"))
        event = current.per_question["q1"]["followup_events"][-1]
        self.assertEqual(event["source"], "none")
        self.assertEqual(event["chain_node_id"], "")
        self.assertFalse(event["applied"])
        self.assertEqual(current.stage, "SUMMARIZING")
        record.assert_not_called()

    def test_skip_repeat_and_budgets_prevent_history_hit(self):
        for reason in ("skip", "repeat", "rounds", "followups"):
            with self.subTest(reason=reason):
                current = state()
                self.history_node(current)
                answer = "不会" if reason == "skip" else ANSWER
                question = current.plan[0]["text"] if reason == "repeat" else NEXT_QUESTION
                if reason == "rounds":
                    current.total_rounds = 1
                if reason == "followups":
                    current.per_question["q1"]["followups_so_far"] = 2
                self.run_turn(current, decision(source="chain", chain_triggered=True,
                    chain_node_id="history-1", trigger_evidence=answer, follow_up_question=question), answer)
                event = current.per_question["q1"]["followup_events"][-1]
                self.assertFalse(event["applied"])
                self.assertEqual(current.stage, "SUMMARIZING")

    def test_history_context_describes_candidates_and_trigger_mapping(self):
        current = state()
        self.history_node(current)
        text = InterviewEngine(Model())._question_context(current, "q1")
        self.assertIn("历史 TG 候选", text)
        self.assertNotIn("已验证 TG", text)
        self.assertIn("when", FOLLOW_UP_SYSTEM)
        self.assertIn("逐字", FOLLOW_UP_SYSTEM)

    def test_real_store_changes_only_on_valid_applied_history(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "tg.json"
            store = TraceGraphStore(path)
            node_id = store.ingest_chain({"project": "支付项目", "chains": [{"intent": "结果未知",
                "when": "扣款后记录请求号", "problem": NEXT_QUESTION}]},
                scene_anchor_ids=["scene:payment"], session_id=1)["nodes"][0]["probe_id"]
            current = state()
            material = store.retrieve(scene_anchor_ids=["scene:payment"], session_id=current.session_id)
            current.tg_material = [{"project": "支付项目", **material}]
            with patch("app.services.tg_graph._path", return_value=path):
                InterviewEngine(Model(decision(source="chain", chain_triggered=True,
                    chain_node_id=node_id, trigger_evidence="扣款成功"))).handle_answer(current, ANSWER)
            saved = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(saved["nodes"][node_id]["hit_count"], 1)
            self.assertEqual(current.tg_last_probe_id, node_id)
            restored = InterviewState.from_dict(current.to_dict())
            self.assertEqual(restored.per_question["q1"]["followup_events"][-1]["source_kind"], "history_tg")


class ParallelAdapterTests(unittest.TestCase):
    def test_real_adapter_runs_roles_concurrently_and_preserves_order(self):
        barrier = threading.Barrier(2, timeout=3)
        adapter = OpenAiLlm.__new__(OpenAiLlm)

        def call(system, user):
            barrier.wait()
            return {"role": system}

        with patch.object(adapter, "chat_json", side_effect=call):
            result = adapter.chat_json_many([("followup", "answer"), ("score", "answer")])
        self.assertEqual(result, [{"role": "followup"}, {"role": "score"}])


if __name__ == "__main__":
    unittest.main()
