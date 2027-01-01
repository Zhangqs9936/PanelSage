# PanelSage 架构与接口映射

仓库：[Zhangqs9936/PanelSage](https://github.com/Zhangqs9936/PanelSage)。项目品牌、仓库链接和新部署名称统一为 PanelSage。下方源码索引注明其冻结提交；架构交付目录不计入应用源码清单。

**架构定性：前后端分离、按职责分层的单体应用；后端以自研状态机组织多角色模型调用，配套内存图检索与多种基础设施适配器。** `InterviewEngine` 是状态推进的中心，`LlmPort` 是主要模型接口；MG/SG 与 TG 是不同的数据组织和存储模块。部署单元、逻辑分层、模型角色三个视角需要分别阅读。

本次工作的关系与状态为“新增独立架构文档，描述已有实现”。主线实现保留；没有引入新运行依赖、调整接口、训练模型、运行付费评测或修改历史结果。验收依据是图中名称能定位到源码、依赖能定位到调用、外部接口能定位到路由与契约。静态梳理不构成运行正确性或生产部署状态的证明。

## 阅读入口与覆盖

| 交付物 | 内容 |
|---|---|
| [总览 PNG](architecture/overview.png) / [SVG](architecture/overview.svg) | 固定六层布局，同层模块水平对齐；可用于讨论和演示 |
| [全部 Mermaid 图](architecture/DIAGRAMS.md) | 总览、核心模块依赖、部署三种视图；每条边按调用方指向被调用方阅读，明确标注的数据关联边除外 |
| [模块索引](architecture/MODULES.md) | Python / TypeScript 源码模块、公开符号及显式内部导入 |
| [外部接口索引](architecture/INTERFACES.md) | 104 个显式路由：103 个 HTTP 操作、1 个 WebSocket 端点；包括处理器签名、返回声明及前端同形路径匹配 |
| [覆盖清单](architecture/COVERAGE.md) | 347 个应用基准文件及阅读边界 |
| [机器可读源码索引](architecture/source-index.json) | 文件 SHA-256、行数、155 个 Python 文件的 AST、86 个 TS/TSX/MJS 文件的依赖／导出／接口字符串 |

覆盖包括前端、后端、测试、离线评测、部署、CI 及静态资源清单。Python 逐文件解析；TypeScript 逐文件提取依赖和接口字符串；核心执行、检索、通道、媒体、判题和持久化路径对照了实现。二进制、题库内容和锁文件按数据／资源处理，不把它们误列为应用模块。本文不声称每一行都经过了正确性审查。

## 六个逻辑层

![PanelSage logical module layers](architecture/overview.png)

总览以完整中文模块名、代码标识符和项目职责呈现模块；技术栈及专用名称保留原名。`ChannelRuntime` 是通道运行时接口，约定用户、会话管理与答题能力；`FeishuInterviewRuntime` 是飞书运行时适配器，实现该接口并复用现有会话命令。框内多行表示同一职责分组，箭头展示选定的组间接口；全部接口关系以本页矩阵和索引补全。Nginx、Compose 与开发代理在部署视图展示。

| 层 | 规范名称 | 现有模块／接口 | 源码落点与边界 |
|---|---|---|---|
| L1 | 表示层 / Presentation | Next.js App Router、React Components、Monaco、Browser Media APIs、客户端 hooks / lib | `frontend/app`、`components`、`hooks`、`lib`；本地 React 状态与浏览器存储由这一层管理 |
| L2 | 接口适配层 / Interface Adapters | FastAPI `APIRouter`、HTTP/JSON、Multipart、SSE、WebSocket、Feishu 入站适配 | `backend/app/api` 的协议声明及序列化；`feishu_events`、`feishu_ws`、`feishu_cli`、`feishu_dispatch` |
| L3 | 应用层 / Application | 命令处理、后台创建、提交幂等、资源所有权检查、数据库工作单元、外部通道运行适配 | `api/interview.py`、`interview_operations.py`、`creation_recovery.py`、其余 API 处理器、`admin_*_service`、`FeishuInterviewRuntime`、`daily_question` |
| L4 | 编排与领域层 / Orchestration and Domain | `InterviewEngine`、各 Mixin、`GraphRetrievalRuntime`、`GraphSeedResolver`、`GraphRetriever`、`GraphIndex`、`FeishuOrchestrator`、`ChannelRuntime`、确定性计算规则 | `services/interviewer_engine`、`graph_retrieval*`、`graph_seed_resolver`、`feishu_orchestrator`、`code_judger`、`recording_replay`、`resume_review`、`growth` |
| L5 | 基础设施适配层 / Infrastructure Adapters | `LlmPort` 实现、SQLAlchemy、现有 Repository、文件／Redis 适配、MCP／OpenAPI、STT/TTS、执行器、文档输出器 | `services/llm`、`db.py`、`repositories`、`graph_snapshot`、`tg_graph`、`session_checkpoint`、`mcp_minutes`、`code_runner`、`code_sandbox`、`stt`、`tts`、`report_*` 等 |
| L6 | 资源层 / Resources | PostgreSQL / SQLite、Redis、文件系统、OpenAI 兼容服务、MCP / OAuth 服务、Feishu、Edge TTS、Docker Runner | 由配置和部署环境提供；部分资源为可选项或开发／生产替代项 |

这是对现有实现的**逻辑职责分类**。当前目录没有一一对应的六层包结构：同一文件可同时承载 L2 的路由和 L3 的命令；`GraphRetrievalRuntime` 组合图算法、模型和快照；`TraceGraphStore` 同时封装 TG 召回与持久化；`growth` 既包含确定性聚合，也包含可选模型调用。不能把图中的逻辑分组解释成已经完成的严格依赖隔离。

横切模块包括 `Settings`、Pydantic schemas、`InterviewState` / `PerQuestion`、`deps`、`auth_service`、`billing`、`UsageSink`、`llm_usage_stats`、中间件、追踪、日志和告警。它们服务于多条路径，不作为面试引擎的下游业务步骤。

## 关键模块与内部接口

下表的函数名、类名均为现有代码。更细的签名、私有方法、导入和静态调用表达式见模块索引及 `source-index.json`。

| 调用方 | 被调用模块／接口 | 输入 → 输出 | 约束与持久化位置 |
|---|---|---|---|
| `frontend/app`、Components | `lib.api.api<T>(path, options)` | 路径、`RequestInit` → JSON / `undefined`，失败抛 `ApiError` | 注入 Bearer；FormData 使用浏览器生成的 multipart；204 不解析 JSON |
| `ClientPage` | `useInterviewWebSocket` | `sessionId`、回调 → `sendAnswer/resync/isOpen` 等 | WebSocket 打开时优先提交；打开前可使用 SSE；发送后发生不确定结果时查询状态确认 |
| `ClientPage` | `lib.sse.streamPost` | POST body → `onToken/onDone/onError` | `token/done/error` 事件；仅传输片段不代表数据库已提交 |
| `create_session` | `_plan_session_background` | 会话／用户 ID、请求 dict、去重信息 → 后台更新 | 先持久化 `creating` 再启动 FastAPI `BackgroundTasks`；任务仍在后端进程内 |
| `_plan_session_background` | `InterviewEngine.create` | 原始文本、profile、岗位、预算等 → `(InterviewState, opening)` | 完成检索与题单，初始 stage 为 `INTRO`；API 负责 SQL 写入 |
| HTTP / SSE / WebSocket / `FeishuInterviewRuntime` | `_submit_answer_command` | `AnswerRequest`、身份、会话 ID、可选 token callback → 结果 dict | 复用 `run_operation`，随后保存检查点 |
| `_submit_answer_command`、`submit_code`、退出命令 | `run_operation` | ID、kind、payload、action → 已提交结果或已保存确认 | `(session_id, request_id)` 唯一；同 ID 不同内容 409；支持 `expected_version`；不传提交 ID 时由服务端生成 |
| `_advance` | `handle_intro / handle_answer` | state、文本 → `(state, message)` | `handle_answer` 在副本上执行，成功后发布状态；API 写 Question / Answer / Session |
| `_submit_code` | `handle_coding` | state、确定性 verdict、AI score/review → `(state, message)` | verdict 与模型点评分别存储；由应用命令事务提交 |
| `_close_with_report` | `finish_interview` | state → `(state, report)` | 单次模型预算 240 秒；模型失败仍可形成有 `generation_status=fallback` 的结果 |
| `InterviewEngine` | `LlmPort` | system/user、可选调用参数 → dict / str / Iterator | `chat_json`、`chat_json_many`、`chat_text`、`chat_stream`；通过构造注入 |
| `OpenAiLlm` | OpenAI SDK Chat Completions | messages / response_format → 模型文本、JSON、usage | `chat_json_many` 用线程池并发并按输入顺序取结果；上限 4 |
| `StreamingLlm` | 内部 `LlmPort`、`on_token` | 同一模型契约 → 流式回调 | 装饰器；已确定文本也可由 `emit_tokens` 分片发出 |
| `RetrievalMixin` | `knowledge_retrieval.retrieve/search_questions` | roles/company/skills/scenes/history → hits | A 路始终保留；本地题库存在时优先读取，否则从发布图快照投影题库 |
| `RetrievalMixin` | `GraphRetrievalRuntime.retrieve_projects` | profile、岗位、去重、预算 → hits/projects/release/selected 等 | 默认 B 路图实现；关闭、异常或无有效题时回到原 B 路 |
| `GraphRetrievalRuntime` | `GraphSeedResolver.resolve` | 单项目原文、模型端口 → `ResolvedProjectSeeds` | 场景／概念 ID 必须属于目录；evidence 必须逐字出现在当前项目文本 |
| `GraphRetrievalRuntime` | `GraphRetriever.project_retrieve` | `ProjectQuery`、config、去重与随机种子 → candidates/questions/meta | SG 的内部通道名是 `kg`；MG 通道名是 `mg`；有界遍历和通道配额 |
| `GraphRetrievalRuntime` | `graph_reranker.rerank` | 候选、项目与岗位上下文 → 同一候选集的排序 | 结果必须是候选 ID 的完整排列；失败使用规则排序，不能新增或丢弃候选 |
| `RetrievalMixin` | `project_cross.build_project_chains` | profile、素材、目标岗位 → 项目链列表 | 与 `state.plan` 分开生成；最多 3 个项目；主问规划不等于当前追问链 |
| `RetrievalMixin` / `RuntimeMixin` | `TraceGraphStore` | 锚点／生成链／采用事件 → nodes、paths、bool | `retrieve/ingest_chain/record_trigger`；生成只挂载，实际采用才累计命中与有向顺序 |
| `retrieval_provenance` API | `build_provenance` | 保存的 state、可选图加载器 → 展示 DTO | 不重新检索、不调用模型；两个发布散列匹配时补同版题名 |
| `FeishuOrchestrator` | `ChannelRuntime` | `ChannelUser`、参数或回答 → 通道 DTO / dict | 显式工具白名单；查询／动作分派；默认最多 2 hops |
| `FeishuInterviewRuntime` | `api.interview` 的共享命令 | 通道身份／消息 → 同一 SQL 会话状态 | 当前存在服务模块反向导入 API 的物理耦合；没有新建另一套面试状态机 |
| `api.resume` | `resume_service`、`resume_review`、`resume_analysis` | PDF/文本/profile/layout/note → 文本、dict、树结构 | 原文件位于 uploads；结构和笔记位于 SQL；解析、分析的部分调用自行构造 `OpenAiLlm()` |
| `api.minutes` | `mcp_minutes` | MCP 配置／tool/arguments 或 transcript → 标准化工具结果／analysis | MCP 结果由前端选择导入为 `InterviewRecording`；不会自动成为所有 Agent 的工具 |
| `api.recording_replay` | `timed_transcription`、`recording_replay` | 音频 → segments；问题与 segments → links | 模型选择 segment ID，后端派生时间；人工链接保留；写入前复核 version/revision |
| `api.voice`、minutes / replay | `stt`、`tts` | 音频 → 文本；文本 → MP3 bytes | faster-whisper 本地识别；edge-tts 外部合成；TTS 有内存／文件缓存 |
| `api.code` | `code_judger.run_examples/judge` | code、slug、language、mode → verdict/result | 示例、固定随机种子对拍、性能；LLM 不决定正确性 verdict |
| `code_judger` | `code_runner.run_code` | 代码／用例／题目配置 → results/error/timed_out | `function` / `scratch`；Python、Java、C++、Go |
| `code_runner` | `code_sandbox.run_isolated` → `code_worker` | stdin JSON → stdout JSON | 生产 auto 选择 Docker；不可用返回 unavailable；开发可以使用 local |
| `api.admin` | `AdminService/AdminReviewService/AdminAnalyticsService/AdminTraceService` | schema/query、身份 → 分页／聚合／轨迹 DTO | 查询主要使用 `AdminRepository/AdminAnalyticsRepository`；并非全后端都经过 Repository |
| `api.interview` | `growth.build_growth_timeline/build_growth_insight` | 已保存报告 → 聚合 dict / 可选模型文本 | 聚合与模型解读分开；不会自动触发下一场训练 |
| `api.daily` | `daily_question.get_daily_question` | 数据库、可选岗位／企业 → 日题 DTO | 题库读取与 `DailyQuestion` SQL 缓存；独立于引擎轮次状态 |
| 各类导出处理器 | `report_export/report_pdf/resume_analysis_export` | 已保存的 report / analysis → DOCX / PDF bytes | 不推进引擎；返回二进制响应 |

## 引擎、模型角色与图检索

`InterviewEngine` 通过 Python Mixin 组合行为。所谓多 Agent 在此主要表现为不同 system prompt、不同上下文与结构化输出契约；这些角色由同一引擎和模型适配器调用，并没有各自的常驻进程或消息总线。

| 同层模块 | 接口／关键符号 | 同层协作与外部依赖 |
|---|---|---|
| `RetrievalMixin` | `_plan_retrieval` | 组织 A/B 路、Graph runtime、项目链与 TG；给 state 填素材及溯源 |
| `PlanningMixin` | `_compute_adaptive_rounds`、`_plan_counts`、`_build_plan` | 使用 Context、Guards、BaguMixin、题库；生成 `plan` 与 `per_question` |
| `BaguMixin` | `_bagu_from_bank` | 图运行时叶子题池或原检索题库；模型选题与规则校验 |
| `RuntimeMixin` | `handle_intro/handle_answer/handle_coding` | 使用 Context 与 Guards；出题、并行调用、轮次推进、实际 TG 采用反馈 |
| `ContextMixin` | `_question_context`、`_score_context`、`_followup_chain_sources` | 按角色准备材料；限定本轮展示的来源 ID；组装当前链和历史 TG |
| `ReportMixin` | `finish_interview`、`_sanitize_report` | 依据真实逐轮数据生成并校准输出；`handle_ask_back` 兼容历史状态 |
| `guards` / `constants` | 去重、空答、分数字段、预算常量 | 普通函数／常量模块；由多个 Mixin 共用 |

模型角色接口集中在 `backend/app/prompts/interview.py`。`OPENING_SYSTEM`、`ROUTER_SYSTEM`、`PLANNER_SYSTEM`、`BAGU_SELECT_SYSTEM`、`ASK_QUESTION_*`、`REFERENCE_ANSWER_SYSTEM`、`FOLLOW_UP_SYSTEM`、`SCORE_SYSTEM`、`FINAL_REPORT_SYSTEM`、`ALGO_REVIEW_SYSTEM` 都是实际 prompt 常量。主引擎以 `chat_json_many([(FOLLOW_UP_SYSTEM, follow_ctx), (SCORE_SYSTEM, score_ctx)])` 并行取得两个结果，然后执行类型、来源、证据、重复和预算检查。

HTTP 请求模型主要是 Pydantic；引擎 state 是 dataclass；角色结果多数仍是 dict，依靠运行时检查约束。图上不添加不存在的 `PlannerAgent` 类或统一的 Agent RPC 协议。前端 `CoderAgentFloat` 仅为 demo 模式下的外部链接展示组件，也不计作本项目的 Agent 运行时。

检索调用关系为：

```text
RetrievalMixin._plan_retrieval_impl
  ├─ knowledge_retrieval                         [A]
  ├─ GraphRetrievalRuntime.retrieve_projects     [B, default]
  │    ├─ GraphSeedResolver.resolve
  │    ├─ GraphRetriever.project_retrieve
  │    │    ├─ _kg_events                        [SG]
  │    │    └─ _concept_events                   [MG]
  │    └─ deduplicate / select_quota / rerank
  ├─ b_lane_query + knowledge_retrieval          [B, fallback]
  ├─ project_cross.build_project_chains
  └─ TraceGraphStore.retrieve / ingest_chain
```

内部 `kg` 指场景通道，即 README 的 SG；`mg` 指知识元数据通道。它们共用一个只读发布快照和 `GraphIndex`。TG 使用独立 JSON 文件及 `ProbeNode`，通过 `MOUNTS_PROBE` 挂到锚点，通过 `OBSERVED_NEXT` 记录实际先后关系。架构图中的 MG、SG、TG 不能直接理解成三个独立图数据库。

## 对外协议与调用方

16 个 Router 在 `backend/app/main.py` 挂载；另有 `/api/health` 与 `/api/ready` 两个应用级路由。下表按协议／路径分组，精确方法和请求签名以 [104 项索引](architecture/INTERFACES.md) 为准。

| 接口族 | 处理模块 | 主要客户端／适配器 |
|---|---|---|
| `/api/auth/*` | `api.auth`、`deps`、`auth_service`、`feishu_oauth` | `AuthModal`、AppShell、dashboard、settings、飞书 OAuth 回调页 |
| `/api/resume*` | `api.resume`、`resume_*`、`sample_resume` | resume pages、ResumeReviewBoard、ResumePreviewModal、DefaultResumeModal |
| `/api/interview/session`、`/{id}/create-progress` | `api.interview` | `app/interview/new/page.tsx` |
| `/api/interview/session/{id}`、`/answer`、`/abandon` | `api.interview`、`interview_operations` | Interview ClientPage、脚本、Feishu runtime 的共享内部命令 |
| `/api/interview/session/{id}/answer/stream` | `submit_answer_stream` | `lib/sse.streamPost`，HTTP POST + `text/event-stream` |
| `/ws/interview/{id}` | `api.interview_ws` | `useInterviewWebSocket`、`lib/ws` |
| `/{id}/code/run`、`/{id}/code/submit` | `api.code` | `CodeEditor` |
| `/{id}/report`、`/{id}/report/export` | `api.interview`、文档输出模块 | Report ClientPage；JSON 或二进制下载 |
| `/{id}/retrieval` | `api.retrieval_provenance` | report retrieval ClientPage |
| `/api/interview/history`、`/growth`、`/growth/insight` | `api.interview`、`growth` | history / growth / dashboard pages |
| `/api/minutes/config`、`/mcp/*` | `api.minutes`、`mcp_minutes` | minutes / settings pages；OAuth callback |
| `/api/minutes/recordings*`、`/{id}/audio`、`/transcribe`、`/analyze` | `api.minutes`、STT、MCP 分析模块 | minutes page；JSON、Multipart、音频二进制 |
| `/api/minutes/recordings/{id}/replay*` | `api.recording_replay`、对应 service | replay ClientPage；`base + suffix` 动态组合接口路径 |
| `/api/voice/status`、`/transcribe`、`/tts` | `api.voice` | `useRecordedTranscription`、`useVoiceEnabled`、`fetchTtsBlob` |
| `/api/settings/llm`、`/usage*` | `api.settings`、`llm.manager`、`llm_usage_stats` | settings / usage pages |
| `/api/admin/*`、`/api/observability/*` | Admin 服务／Repository、metrics / trace | admin pages、AnalyticsDashboard、TraceTimeline；admin 依赖校验 |
| `/api/meta/*`、`/api/daily/question`、`/api/feedback*` | 对应 Router / service | 新建页、dashboard、FeedbackModal |
| `/api/feishu/event` | `api.feishu`、`feishu_events/dispatch` | Feishu HTTP 事件；官方 WS 与 CLI 亦可进入同一 dispatch |
| `/api/health`、`/api/ready` | `app.main` | 容器探针、运维检查、Admin dashboard |

### SSE 与 WebSocket 的共同结果契约

| 方向 | 类型 | 载荷／语义 |
|---|---|---|
| WebSocket 客户端 → 服务端 | `answer` | `text`、可选 `submission_id`、可选 `expected_version` |
| WebSocket 客户端 → 服务端 | `ping/heartbeat`、`resync` | 活性探测或重新读取快照 |
| WebSocket 服务端 → 客户端 | `snapshot` | SQL 派生会话视图；另附 `checkpoint_seq` |
| SSE / WebSocket 服务端 → 客户端 | `token` | 展示文本片段；不能作为最终提交确认 |
| SSE / WebSocket 服务端 → 客户端 | `done` | `message/stage/status/finished/report` 等最终结果 |
| SSE / WebSocket 服务端 → 客户端 | `error` | SSE 的 data 为可显示错误值；WS 使用 `message` 并可带 `status` |
| WebSocket 服务端 → 客户端 | `pong` | 心跳响应 |

`AnswerRequest.text` 为 1–2000 字符非空文本。`CodeSubmitRequest` 与文字提交复用提交 ID、版本字段。相同 ID 成功结果可以重放；不传 ID 的重试不自动获得相同的幂等身份。飞书通道当前复用相同命令入口，但没有为每条提交提供与网页相同的稳定 submission_id。

## 状态与数据所有权

| 数据／契约 | 权威来源与适配模块 | 上下游关系 |
|---|---|---|
| `InterviewState` / `PerQuestion` | `schemas/interview.py`；完整状态序列化至 `InterviewSession.state_json` | 引擎消费与产出；应用层负责 SQL 事务；plan/history/turns/diagnostics 都属于同一场会话 |
| `InterviewSession.status` 与 `InterviewState.stage` | SQL 元数据与 state 内字段 | status 有 creating/active/finished/failed/abandoned 等；stage 有 INTRO/ASKING/SUMMARIZING/FINISHED，ASK_BACK 作为旧会话兼容 |
| `InterviewOperation` | SQL 唯一约束、claim/deadline、Session 乐观版本 | 跨通道互斥与确认结果；启动及定期恢复任务回收遗留／过期操作 |
| `Question/Answer/CodeSubmission/ScoreReport` | SQLAlchemy ORM 模型 | 由应用命令提交；ScoreReport 对 session 唯一；报告另有 generation_status |
| `session_checkpoint` | Redis 优先，文件兜底 | 是会话视图快照；WS 重连实际重新读取 SQL，检查点提供 seq；不能替代 SQL 权威 state |
| MG / SG | `backend/graph/mgkg-45033-active-v1.zip` → `read_snapshot` → `GraphIndex` | 校验 manifest、节点／边散列和数量；内存索引只读 |
| 本地可编辑题库 | `data/knowledge_base/questions_dedup.jsonl`、`knowledge.jsonl` | 位于运行环境、默认不跟踪；缺题库时 `load_questions` 可使用图发布投影 |
| TG | `TraceGraphStore` → `data/tg_graph.json` | 独立可变存储；生成、曝光、实际采用分别记数；文件原子替换与进程内锁，不能据此宣称跨进程 SQL 原子性 |
| `WorkingMemory` | `feishu_orchestrator.MemoryStore` → 用户对应 JSON | 保存通道 phase/session_id/slots/最近对话；不代替 InterviewState |
| `Resume/ResumeBulletNote` | SQL；PDF 在 `data/uploads` | profile/layout/note 与原文件分开；示例资源来自 bundled |
| `InterviewRecording` | SQL 元数据、transcript、analysis；音频位于 `data/uploads/recordings/{user_id}` | MCP 导入和文本粘贴也可以没有音频 |
| `RecordingReplay` | SQL；一条 Recording 对应至多一条 Replay | version + audio_identity/transcript_hash/analysis_hash；音频或复盘变化使旧 links 失效 |
| Replay segments / links | `validate_segments/make_link/align_questions` | segment ID 为 s1…；自动链接证据必须在连续片段原文；start/end 由服务器派生 |
| `UserLlmSetting/UserMinutesSetting` | SQL 中的加密凭据与配置 | `llm.manager` 和 MCP OAuth 适配器读取；图与客户端不直接持有密钥 |
| `LLMUsage` | `UsageSink` 在接入的调用路径记录 | 核心引擎和 replay align 已接入；不能推断简历解析、全部飞书／minutes 路径都使用同一 sink |
| `QuotaGrant/UserFeedback/TagMismatchReview/DailyQuestion/SystemLog/User` | 相应 ORM 模型与应用服务 | 属于外围应用模块；通过身份、会话、题目等引用与核心关联 |
| logs、metrics、trace | 文件、进程内 registry 及部分 SQL 系统日志 | `metrics` 非持久时序数据库；节点 trace 为 JSONL；用量记录另在 SQL |

`total_rounds` 在运行代码中参与追问预算判断；达到这一数值并不意味着全部主问已经结束。最终阶段和是否结束由 state 与命令结果判定，不能在客户端只按计数推断。

## 部署与离线工程边界

部署图源见 [deployment.mmd](architecture/deployment.mmd)，可渲染版本见 [DIAGRAMS.md](architecture/DIAGRAMS.md)。

| 运行形态 | 实际模块与连接 |
|---|---|
| Docker Compose | Nginx 统一入口；`/` → Next.js :3000；`/api/`、`/ws/` → Uvicorn :8001；Redis 默认启动，PostgreSQL 在 bundled-db profile 下启动 |
| 后端进程 | FastAPI、后台创建任务、SSE/WS producer 线程、恢复协程、可选 lark-oapi 长连接同属后端运行时；没有独立 Celery worker 声明 |
| SQL | SQLite 为 Settings 开发默认值；PostgreSQL 由 DATABASE_URL 配置；`create_all + ensure_schema` 负责初始化／补列，不是 Alembic 迁移目录 |
| 判题 | Docker Runner 是生产执行适配能力；基础 Compose 未自动提供完整 Docker CLI／daemon 连接配置，不能把 Compose 启动等同于沙箱可用 |
| 源码开发 | Next.js rewrites 代理 `/api/:path*`；当前 next.config 没有对应 `/ws/` rewrite，直连开发与 Nginx 统一入口应分别配置／核查 |
| GitHub Pages | `NEXT_PUBLIC_DEMO_MODE=1`、`output:export`，走 `lib/demo.ts` 和静态资源；属于独立演示交付路径 |
| 可选消息投递 | `tag_mismatch_queue` 可导入 RocketMQ 客户端发送；无配置／无依赖时跳过；它没有成为默认请求编排总线 |
| CI | `ci.yml` 定义 Python 编译导入、回归、评测契约、前端构建、判题镜像构建、Compose 联调；`pages.yml` 负责静态导出部署 |
| 离线评测 | `evaluation/` 的 prepare/retrieval/vector/latency/tg/review/scoring/report；BGE/ONNX 向量基线属于评测路径，不作为线上向量数据库画入主架构 |

默认图谱是 ZIP/JSONL + 内存索引，当前代码不依赖 Neo4j；默认运行主线也没有 LangGraph、AutoGen 或向量数据库适配器。后续若引入这些技术，应作为单独候选记录并验证，本文不预设替换结论。

## 现有接口耦合与文档使用规则

以下是本提交的结构事实，用于后续定位修改范围，不构成自动重构计划。

1. `api.interview` 同时具有 L2 路由和 L3 命令职责；`api.code`、`api.interview_ws`、`FeishuInterviewRuntime` 直接复用其私有函数。
2. Repository 只覆盖部分管理模块；其余 API 和 service 仍直接使用 ORM Session。
3. 核心引擎的 `LlmPort` 通过构造注入；简历解析／分析、部分外围服务仍会直接构造 `OpenAiLlm()`，模型配置与用量接入并不完全统一。
4. `InterviewState`、SQL 操作确认、Redis 检查点、TG JSON 和飞书 WorkingMemory 是独立状态域；SQL 命令事务不会自动覆盖文件副作用。
5. 图 B 路与旧 B 路有显式切换和回退，A 路保留；当前追问链与历史 TG 同时提供候选，各自来源需要按 ID 和证据核对。
6. MCP 是对外材料服务的客户端适配；`FeishuOrchestrator` 的本地工具表和 MCP tool 不是一个统一的运行时注册中心。

维护架构图时，以实际调用路径为依据。变更一个模块，先检查其直接接口、调用方、存储所有权和回退条件；没有独立证据前，保留既有基线和历史结果。细小职责调整只更新相应模块和映射，避免因为图的分层而扩大代码改动。

## 本次验证与复现

架构索引的生成不导入应用，不启动数据库，不访问模型或外部 MCP。Windows / PowerShell 7 下重建总览图使用 .NET System.Drawing：

```powershell
python architecture/build_index.py
pwsh -NoProfile -File architecture/render_overview.ps1
```

`build_index.py` 默认固定到本文基准提交，直接读取该提交的 Git 文件内容，避免本地换行符和未提交修改影响索引。更新代码后，使用 `--revision <commit>` 显式选定新基准并同步审阅本文；架构交付目录自身不计入被分析的应用清单。源码索引是静态近似，不做完整类型推断；动态属性、条件导入、拼接 URL 和回调关系需要结合本页人工映射。

文档验收包括：Git 基准内容的哈希与路由核验、本地文件链接检查、索引重复生成一致性、总览图脚本复现及 PNG 目视检查。部署图按基础 Compose 的 HTTP/WS 连接描述，不预设 TLS。此次未重新测量模型效果；前端品牌提交已独立通过类型检查、生产构建与首页 HTTP 检查，不能据此推断其他模块的运行状态。
