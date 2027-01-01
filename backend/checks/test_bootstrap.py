"""Regression checks for saved model keys, report budgets and PDF layout."""
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch

from cryptography.fernet import Fernet

from app.schemas.interview import InterviewState
from app.services.interviewer_engine import InterviewEngine
from app.services.llm.client import OpenAiLlm
from app.services.llm.manager import decrypt_key, encrypt_key, settings
from app.services.report_pdf import build_report_pdf


class BootstrapTests(unittest.TestCase):
    def test_saved_model_key_roundtrips_for_multiple_secret_bytes(self):
        for secret in ("bootstrap-regression-secret", "local-settings-test-32-characters"):
            with self.subTest(secret=secret), patch.object(settings, "jwt_secret", secret):
                encrypted = encrypt_key("fixture-api-key-not-a-real-credential")
                self.assertEqual(decrypt_key(encrypted), "fixture-api-key-not-a-real-credential")
                self.assertNotIn("fixture-api-key", encrypted)
        # Standard and URL-safe encodings represent the same existing key bytes.
        import base64
        import hashlib
        with patch.object(settings, "jwt_secret", "bootstrap-regression-secret"):
            old = Fernet(base64.b64encode(hashlib.sha256(settings.jwt_secret.encode()).digest()))
            self.assertEqual(decrypt_key(old.encrypt(b"existing-fixture").decode()), "existing-fixture")

    def test_report_budget_is_request_scoped_and_does_not_retry(self):
        client = Mock()
        scoped = client.with_options.return_value
        scoped.chat.completions.create.return_value = SimpleNamespace(
            usage=None, choices=[SimpleNamespace(message=SimpleNamespace(content='{"summary":"ok"}'))])
        llm = OpenAiLlm(client=client)
        self.assertEqual(llm.chat_json("system", "user", max_retries=0, timeout_seconds=240), {"summary":"ok"})
        client.with_options.assert_called_once_with(timeout=240, max_retries=0)
        client.chat.completions.create.assert_not_called()
        scoped.chat.completions.create.side_effect = TimeoutError("fixture timeout")
        with patch.object(llm, "_on_llm_error"), self.assertRaises(TimeoutError):
            llm.chat_json("system", "user", max_retries=0, timeout_seconds=240)
        self.assertEqual(scoped.chat.completions.create.call_count, 2)

    def test_finish_uses_explicit_report_budget(self):
        llm = Mock()
        llm.chat_json.return_value = {}
        engine = InterviewEngine(llm)
        state = InterviewState(session_id=900001, resume_raw="fixture", profile={})
        with patch.object(engine, "_report_user", return_value="fixture"), \
             patch.object(engine, "_sanitize_report", side_effect=lambda state, report: report), \
             patch("app.observability.node_trace.append_session_trace"):
            _, report = engine.finish_interview(state)
        self.assertEqual(llm.chat_json.call_args.kwargs, {"max_retries":0, "timeout_seconds":240})
        self.assertEqual(report["generation_status"], "success")

    def test_pdf_without_chinese_font_still_closes_document(self):
        with patch("app.services.report_pdf._pick_font", return_value=None):
            self.assertTrue(build_report_pdf({}, {}).startswith(b"%PDF-"))

    def test_pdf_multiple_sections_reset_line_position(self):
        from app.services.report_pdf import _pick_font
        font = _pick_font()
        if font is None:
            self.skipTest("Chinese font unavailable; fallback tested separately")
        self.assertTrue(Path(font).exists())
        report = {"summary":"测试总结。"*90,
            "per_question":[{"topic":"事务", "question":"怎样处理并发更新？", "score":6,
                "my_answers":["使用条件更新。"*80, "记录影响行数。"], "feedback":"继续解释失败边界。"}],
            "strengths":["明确状态"], "weaknesses":["遗漏竞争条件"], "suggestions":["补充并发测试"]}
        self.assertTrue(build_report_pdf(report, {}).startswith(b"%PDF-"))


if __name__ == "__main__":
    unittest.main()
