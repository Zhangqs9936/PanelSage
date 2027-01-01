# PanelSage 架构图

基准：`444ef5d6670f60fa3036e60b6596a9928ebdb27a`。

总览对应逻辑职责；核心图对应调用／组合／明确标注的数据关系；部署图对应进程与资源。

固定同层对齐版本：[PNG](overview.png) / [SVG](overview.svg)。

## 逻辑分层总览

```mermaid
flowchart TB
    subgraph L1["L1 表示层 · Presentation"]
        direction LR
        WEB["Next.js App Router · React · TypeScript<br/>页面与组件层<br/>组织页面布局、组件交互与页面状态"]
        COMPONENTS["Monaco · Browser Media APIs<br/>浏览器能力适配<br/>提供代码编辑、录音与语音输入"]
        CLIENT["hooks/ · lib/<br/>api · sse · ws · demo<br/>前端通信与状态工具<br/>封装请求、连接恢复、本地草稿与演示数据"]
    end
    subgraph L2["L2 接口适配层 · Interface Adapters"]
        direction LR
        HTTP["FastAPI APIRouter<br/>HTTP JSON · Multipart · Binary<br/>HTTP 接口适配器<br/>接收请求并执行参数与身份校验"]
        STREAM["interview_ws<br/>interview.submit_answer_stream<br/>流式通信适配器<br/>传输回答与生成片段，返回会话快照"]
        CHANNEL["feishu_events · feishu_ws<br/>feishu_cli · feishu_dispatch<br/>飞书消息适配器<br/>接收事件、去重并分派入站消息"]
    end
    subgraph L3["L3 应用层 · Application"]
        direction LR
        COMMAND["api.interview<br/>interview_operations · creation_recovery<br/>会话命令处理<br/>协调创建、提交幂等与状态持久化"]
        HANDLERS["api.resume · api.minutes<br/>api.recording_replay · api.code<br/>应用请求处理<br/>连接简历、录音、回放与代码执行模块"]
        ADMIN["admin_*_service · daily_question<br/>api.auth · api.settings · api.meta<br/>应用管理服务<br/>处理账号配置、管理查询与每日题"]
        CHANNEL_RUNTIME["FeishuInterviewRuntime<br/>飞书运行时适配器<br/>实现通道接口并复用现有会话命令"]
    end
    subgraph L4["L4 编排与领域层 · Orchestration and Domain"]
        direction LR
        ENGINE["InterviewEngine<br/>RetrievalMixin · PlanningMixin · BaguMixin<br/>RuntimeMixin · ContextMixin · ReportMixin<br/>面试引擎<br/>统筹题单、追问与评分，推进并校验面试状态"]
        GRAPH["GraphRetrievalRuntime<br/>GraphSeedResolver · GraphRetriever · GraphIndex<br/>图检索运行时<br/>解析检索起点，召回、去重并重排候选题"]
        FEISHU["FeishuOrchestrator<br/>飞书会话编排器<br/>识别消息意图并分派工具调用"]
        CHANNEL_PORT["ChannelRuntime<br/>通道运行时接口<br/>约定用户、会话管理与答题能力，供飞书编排器调用"]
        CORE["code_judger · recording_replay<br/>resume_review · growth<br/>领域规则模块<br/>执行判题与录音定位校验，组装简历结构与成长统计"]
    end
    subgraph L5["L5 基础设施适配层 · Infrastructure Adapters"]
        direction LR
        LLM["LlmPort<br/>OpenAiLlm · StreamingLlm<br/>模型接口与适配器<br/>统一结构化调用、并行调用与流式输出"]
        ORM["SQLAlchemy · db<br/>AdminRepository · AdminAnalyticsRepository<br/>数据库访问层<br/>管理数据库连接、查询和事务"]
        STATE["graph_snapshot · TraceGraphStore<br/>session_checkpoint · MemoryStore · question_bank<br/>状态与文件存储适配器<br/>读取图快照，保存检查点、追问轨迹和通道记忆"]
        IO["mcp_minutes · feishu_openapi<br/>stt · timed_transcription · tts<br/>code_runner · code_sandbox<br/>report_export · report_pdf<br/>外部资源适配器<br/>接入材料、语音与隔离执行环境，将报告导出为文档"]
    end
    subgraph L6["L6 资源层 · Resources"]
        direction LR
        SQL[("PostgreSQL / SQLite<br/>持久化用户、会话与作答数据")]
        REDIS[("Redis<br/>缓存会话视图与检查点序号")]
        FILES[("ZIP · JSONL · JSON<br/>PDF · Audio · Logs<br/>保存图快照、音频与运行记录")]
        REMOTE["OpenAI-compatible API<br/>MCP Server · Feishu · Edge TTS<br/>提供模型推理、外部材料、消息与语音服务"]
        RUNNER["Docker Runner<br/>Python · Java · C++ · Go<br/>隔离代码执行环境<br/>执行用户代码并限制资源使用"]
    end
    subgraph CROSS["横切模块 · Cross-cutting"]
        direction LR
        CONTRACT["Settings · Pydantic Schemas<br/>InterviewState · PerQuestion<br/>配置与数据契约<br/>统一配置、请求校验与面试状态结构"]
        POLICY["deps · auth_service · billing<br/>UsageSink · llm_usage_stats<br/>访问控制与用量管理<br/>校验身份与额度，记录模型调用用量"]
        TRACE["TraceMiddleware · LoadAlertMiddleware<br/>metrics · node_trace · system_log<br/>feishu_notify · alert_throttle<br/>可观测性与告警<br/>关联请求和节点追踪，汇总指标与告警"]
    end
    WEB --> COMPONENTS --> CLIENT
    CLIENT -->|"HTTP / JSON / Multipart"| HTTP
    CLIENT -->|"SSE / WebSocket"| STREAM
    HTTP --> COMMAND & HANDLERS & ADMIN
    STREAM -->|"_submit_answer_command"| COMMAND
    CHANNEL -->|"handle_inbound"| FEISHU
    FEISHU --> CHANNEL_PORT
    CHANNEL_PORT -->|"start_session / submit_answer"| CHANNEL_RUNTIME
    CHANNEL_RUNTIME -->|"_submit_answer_command"| COMMAND
    COMMAND -->|"InterviewState"| ENGINE
    HANDLERS --> CORE
    ENGINE --> GRAPH
    ENGINE --> LLM & STATE
    GRAPH --> LLM & STATE
    CORE --> LLM & IO
    HANDLERS --> ORM & IO
    COMMAND --> ORM & STATE
    ADMIN --> ORM
    LLM -->|"Chat Completions"| REMOTE
    ORM -->|"SQL"| SQL
    STATE --> REDIS & FILES
    IO --> REMOTE & RUNNER & FILES
    CONTRACT -.-> COMMAND & ENGINE
    POLICY -.-> HTTP & LLM
    TRACE -.-> COMMAND & ENGINE & LLM
    classDef presentation fill:#eaf1ff,stroke:#3768b4,color:#172b4d
    classDef adapters fill:#e8f5f5,stroke:#238484,color:#173c3c
    classDef application fill:#f0edff,stroke:#7860b8,color:#30234f
    classDef core fill:#fff2df,stroke:#b47b28,color:#55370f
    classDef infrastructure fill:#edf5e9,stroke:#5f8c47,color:#29411b
    classDef resources fill:#f2f4f7,stroke:#778394,color:#29323e
    class WEB,COMPONENTS,CLIENT presentation
    class HTTP,STREAM,CHANNEL adapters
    class COMMAND,HANDLERS,ADMIN,CHANNEL_RUNTIME application
    class ENGINE,GRAPH,FEISHU,CHANNEL_PORT,CORE core
    class LLM,ORM,STATE,IO infrastructure
    class SQL,REDIS,FILES,REMOTE,RUNNER resources
```

## 核心模块与内部接口

```mermaid
flowchart TB
    subgraph APPLICATION["应用命令接口 · Application Command Interfaces"]
        direction LR
        CREATE["_plan_session_background<br/>后台会话规划任务<br/>在独立数据库会话中完成题单创建并保存状态"]
        COMMAND["_submit_answer_command<br/>run_operation · _advance<br/>答题命令处理器<br/>协调幂等提交、引擎推进和数据库写入"]
        CODE["_submit_code<br/>代码提交处理器<br/>串联确定性判题、模型点评和会话推进"]
    end
    subgraph COMPOSITION["引擎组合模块 · Engine Composition"]
        direction LR
        ENGINE["InterviewEngine<br/>面试引擎<br/>组织各模块并维护统一的状态推进接口"]
        RET["RetrievalMixin<br/>检索编排模块<br/>汇集岗位题、项目题和追问素材"]
        PLAN["PlanningMixin · BaguMixin<br/>题单规划与选题模块<br/>分配题量，筛选题目并补齐题单"]
        RUN["RuntimeMixin · ContextMixin<br/>面试运行与上下文模块<br/>准备角色上下文，执行问答并推进轮次"]
        REPORT["ReportMixin<br/>报告生成模块<br/>汇总逐轮作答并校验最终评分与报告"]
        GUARD["guards · constants<br/>约束校验与常量<br/>统一去重、空答评分和执行预算规则"]
    end
    subgraph RETRIEVAL["检索模块 · Retrieval Modules"]
        direction LR
        KR["knowledge_retrieval<br/>b_lane_query · recall_boost<br/>题库检索模块<br/>按岗位、技术与场景组织候选题召回"]
        GR["GraphRetrievalRuntime<br/>图检索运行时<br/>协调快照、检索起点、双路召回和重排"]
        RESOLVER["GraphSeedResolver<br/>图检索起点解析器<br/>将项目原文映射到图中的场景与知识点"]
        BFS["GraphRetriever · GraphIndex<br/>图检索器与图索引<br/>执行有界遍历、去重及通道配额选择"]
        RANK["graph_reranker<br/>候选重排器<br/>按项目和岗位相关性重排同一候选集"]
        CHAIN["project_cross<br/>项目追问链生成模块<br/>根据项目与召回素材生成条件式追问候选"]
        TG["TraceGraphStore<br/>追问轨迹图存储<br/>保存节点并按锚点召回，记录实际采用顺序"]
    end
    subgraph ROLES["模型角色契约 · Model Role Contracts"]
        direction LR
        PLANNING["ROUTER_SYSTEM<br/>PLANNER_SYSTEM<br/>题量分配与题单规划契约<br/>按岗位、项目和预算组织题单"]
        ASK["ASK_QUESTION_SYSTEM<br/>ASK_QUESTION_STREAM_SYSTEM<br/>REFERENCE_ANSWER_SYSTEM<br/>提问与参考回答契约<br/>将题签组织为实际问题并补充参考回答"]
        FOLLOW["FOLLOW_UP_SYSTEM<br/>追问决策契约<br/>判断回答缺口，提出追问及来源依据"]
        SCORE["SCORE_SYSTEM<br/>逐轮评分契约<br/>依据当前回答独立生成评分与反馈"]
        FINAL["FINAL_REPORT_SYSTEM<br/>终评报告契约<br/>汇总真实问答与逐轮评分形成报告"]
    end
    subgraph PORTS["模型与存储适配 · Model and Storage Adapters"]
        direction LR
        LLM["LlmPort<br/>OpenAiLlm · StreamingLlm<br/>模型接口与适配器<br/>提供结构化、并行和流式模型调用"]
        SNAP["graph_snapshot.read_snapshot<br/>MG / SG ZIP · JSONL<br/>图快照读取器<br/>校验并读取 MG / SG 发布快照"]
        STATE["InterviewState · PerQuestion<br/>面试状态与逐题状态<br/>承载题单、对话、轮次和评分数据"]
        PERSIST["InterviewSession.state_json<br/>会话状态字段<br/>将引擎状态序列化保存到数据库"]
        TGFILE["data/tg_graph.json<br/>追问轨迹图文件<br/>保存追问节点、曝光与实际采用关系"]
    end
    CREATE -->|"create"| ENGINE
    COMMAND -->|"handle_intro / handle_answer"| ENGINE
    CODE -->|"handle_coding"| ENGINE
    ENGINE --- RET & PLAN & RUN & REPORT
    PLAN & RUN & REPORT --> GUARD
    RET -->|"retrieve / search_questions"| KR
    RET -->|"retrieve_projects"| GR
    RET -.->|"_select_b_lane_query"| KR
    GR -->|"resolve"| RESOLVER
    GR -->|"project_retrieve / bagu_retrieve"| BFS
    GR -->|"rerank"| RANK
    RET -->|"build_project_chains"| CHAIN
    RET -->|"retrieve / ingest_chain"| TG
    RUN -->|"record_trigger"| TG
    PLAN --> PLANNING
    RUN --> ASK & FOLLOW & SCORE
    REPORT --> FINAL
    FOLLOW & SCORE -->|"chat_json_many"| LLM
    PLANNING & ASK & FINAL --> LLM
    RESOLVER & RANK & CHAIN -->|"chat_json"| LLM
    GR -->|"_load_cached / read_snapshot"| SNAP
    TG --> TGFILE
    ENGINE <-->|"state"| STATE
    COMMAND -->|"_save_state"| PERSIST
    CREATE -->|"_save_state"| PERSIST
```

## 部署与外部协议

```mermaid
flowchart TB
    BROWSER["Browser<br/>浏览器<br/>发起页面访问与交互请求"]
    subgraph COMPOSE["Docker Compose"]
        direction TB
        NGINX["nginx · :80<br/>宿主机端口由 HTTP_PORT 配置<br/>转发页面、API 与 WebSocket 请求"]
        NEXT["frontend · Next.js :3000<br/>前端应用<br/>渲染页面并提供客户端交互代码"]
        subgraph BACKEND["后端应用 · backend · Uvicorn :8001"]
            FASTAPI["FastAPI<br/>注册接口并装配应用依赖"]
            TASKS["BackgroundTasks · Threads<br/>asyncio recovery_loop<br/>后台任务与恢复任务<br/>执行会话规划、流式响应和过期操作回收"]
            FEISHU["lark-oapi WebSocket Client<br/>飞书长连接客户端<br/>接收事件并交给统一消息分派器"]
        end
        PG[("postgres:16<br/>bundled-db profile<br/>保存用户、会话、作答与报告")]
        REDIS[("redis:7<br/>缓存会话检查点")]
        DATA[("backend_data<br/>后端数据卷<br/>保存音频、题库与通道记忆")]
        LOGS[("backend_logs<br/>后端日志卷<br/>保存追踪记录与文件检查点")]
        PGDATA[("pgdata<br/>数据库数据卷<br/>保存 PostgreSQL 持久化数据")]
    end
    BROWSER -->|"HTTP / WS（基础 Compose）"| NGINX
    NGINX -->|"/"| NEXT
    NGINX -->|"/api/ · /ws/"| FASTAPI
    FASTAPI --> TASKS
    FASTAPI -->|"DATABASE_URL / SQL"| PG
    FASTAPI -->|"REDIS_URL / checkpoint"| REDIS
    FASTAPI --> DATA & LOGS
    PG --> PGDATA
    LLM["OpenAI-compatible API<br/>执行各模型角色的推理请求"]
    MCP["MCP Server / OAuth Server<br/>外部材料与授权服务<br/>提供工具发现、材料读取与授权"]
    PLATFORM["Feishu OpenAPI / WebSocket<br/>提供飞书消息收发与用户身份接入"]
    EDGE["Edge TTS<br/>将文本合成为语音"]
    FASTAPI -->|"HTTPS Chat Completions"| LLM
    FASTAPI -->|"JSON-RPC / Streamable HTTP"| MCP
    FASTAPI -->|"HTTPS"| EDGE
    FASTAPI -->|"HTTPS"| PLATFORM
    FEISHU -->|"WSS"| PLATFORM
    ROOTLESS["Docker Daemon / Rootless Docker<br/>创建并管理一次性判题容器"]
    CONTAINER["code_worker<br/>Python · Java · C++ · Go<br/>判题工作进程<br/>编译运行代码并返回结构化结果"]
    FASTAPI -.->|"Docker CLI / DOCKER_HOST"| ROOTLESS
    ROOTLESS -->|"stdin / stdout JSON"| CONTAINER
    subgraph DEV["源码开发环境 · Source Development"]
        DEVNEXT["Next.js :3000 / rewrites<br/>将本地 API 请求转发至后端"]
        DEVAPI["Uvicorn :8001<br/>运行本地后端应用"]
        SQLITE[("SQLite<br/>保存本地开发数据")]
        DEVNEXT -->|"/api/:path*"| DEVAPI
        DEVAPI --> SQLITE
    end
    subgraph STATIC["GitHub Pages"]
        EXPORT["Next.js output:export<br/>NEXT_PUBLIC_DEMO_MODE=1<br/>静态演示构建<br/>生成可独立访问的静态演示页面"]
        DEMO["lib/demo.ts · assets/guide<br/>演示数据与使用指南<br/>提供固定样例和静态说明页面"]
        EXPORT --> DEMO
    end
```
