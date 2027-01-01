<p align="center">
  <img src="assets/readme/panelsage-banner.svg" width="100%" alt="PanelSage 智面：从简历出发，用追问检验理解，用复盘积累经验">
</p>

<h1 align="center">智面（PanelSage）</h1>

<p align="center">
  <strong>基于多智能体协作与 GraphRAG 的智能面试系统</strong>
</p>

<p align="center">
  简历驱动备题 · 多轮项目追问 · 在线编程判题 · 实战逐题复盘
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&amp;logoColor=white" alt="Python 3.11+">
  <img src="https://img.shields.io/badge/Next.js-16-111827?logo=nextdotjs&amp;logoColor=white" alt="Next.js 16">
  <img src="https://img.shields.io/badge/FastAPI-009688?logo=fastapi&amp;logoColor=white" alt="FastAPI">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-64748B" alt="MIT License"></a>
</p>

<p align="center">
  <a href="#features">核心功能</a> ·
  <a href="#quick-start">快速开始</a> ·
  <a href="#architecture">系统架构</a> ·
  <a href="#engineering">核心实现</a> ·
  <a href="#evaluation">实测结果</a> ·
  <a href="#development">开发与部署</a>
</p>

**智面（PanelSage）** 面向技术求职者，将简历解析、岗位定向、模拟面试、代码判题与实战复盘串成一条训练路径。系统根据项目业务场景和技术知识点选择问题，依据当场回答决定是否追问，并将逐轮评分、参考答案与真实面试材料整理为可回看的复盘记录。

```text
简历 / 示例项目 → 岗位与方向 → 模拟面试与在线编程 → 报告与选题溯源
                                                    ↓
录音 / 逐字稿 / MCP 导入 → 逐题分析 → 定位回放与人工校正 → 专项加练
```

<a id="features"></a>

## 核心功能

| 能力 | 你可以做什么 |
|---|---|
| **简历驱动的定向备题** | 上传 PDF 或启用内置双项目示例简历，结合目标岗位、企业、JD 和练习重点生成题单；支持混合面与项目、技术、HR 专项练习。 |
| **多角色协作与动态追问** | 按开场、项目深挖、技术问答、算法和综合面推进；追问与评分并行执行，依据回答缺口、重复考点和轮次预算决定下一步。 |
| **GraphRAG 选题与溯源** | 从项目场景、知识点双路召回，去重后重排；报告中可查看项目锚点、候选数量、召回通道及同版本图路径。 |
| **四语言在线编程** | 在 Monaco 编辑器中使用 Python、Java、C++、Go 作答，支持函数与 ACM 模式、示例运行、参考解随机对拍、性能测试及 AI 代码点评。 |
| **真实面试材料复盘** | 支持网页录音、音频上传、逐字稿粘贴，以及通过 MCP 导入钉钉闪记 / QwenNote 材料，生成逐题分析与改进建议。 |
| **逐题定位回放** | 将问题关联到转写时间片段，支持单题播放、循环和人工修正；原录音或点评变化后使旧定位失效，避免播放错位。 |
| **报告、恢复与用量记录** | 查看五维能力报告、逐轮作答和参考答案，导出 Word / PDF；支持检查点恢复、历史记录、成长趋势及 Token 用量查询。 |

<a id="quick-start"></a>

## 快速开始

准备 **Git、Docker Desktop 或 Docker Engine，以及 Docker Compose v2**。Windows 用户请在 WSL 中执行下列 Bash 命令；macOS、Linux 可直接执行。

```bash
git clone https://github.com/Zhangqs9936/PanelSage.git PanelSage
cd PanelSage
bash deploy/start-local.sh
```

脚本会构建前后端镜像、生成本地配置文件 `.env.local`，启动 PostgreSQL、Redis、FastAPI、Next.js 和 Nginx，并将入口绑定到本机。

新部署默认使用 `panelsage-local` Compose 项目。已有部署升级时，先运行 `docker compose ls` 查询当前项目名，并保留原 `.env.local`；使用 `PANELSAGE_COMPOSE_PROJECT=<现有项目名> bash deploy/start-local.sh` 继续使用原容器和数据卷。后续查看日志或停止服务也应将示例中的 `-p panelsage-local` 换成该项目名。不要为改名删除数据卷或更换 `JWT_SECRET`，以免丢失数据或无法解密已保存的模型配置。

打开 **[http://127.0.0.1:8080](http://127.0.0.1:8080)**，完成首次体验：

1. **注册并配置模型**：进入“模型设置”，选择预置服务商，或填写 OpenAI Chat Completions 兼容服务的 Base URL、模型 ID 和 API Key。
2. **启用示例简历**：在开练页预览并使用内置简历，或上传自己的 PDF。
3. **开始一场短练习**：选择目标岗位和练习方向。首次体验可跳过算法题，先完成项目问答与追问。
4. **查看报告与溯源**：结束后查看逐轮点评、参考答案和“选题溯源”，需要时导出 Word / PDF。
5. **体验实战复盘**：粘贴面试逐字稿，或上传自己的面试音频；音频完成时间转写与问题定位后，可逐题播放并人工校正范围。

模型调用需要可用的服务配置。首次音频转写还需下载 Whisper 模型；MCP 导入需完成相应服务的授权。

<details>
<summary><strong>自定义端口、查看状态与停止本地服务</strong></summary>

更换入口端口：

```bash
PANELSAGE_LOCAL_PORT=8081 bash deploy/start-local.sh
```

在项目根目录查看容器和后端日志：

```bash
docker compose --env-file .env.local -p panelsage-local \
  -f docker-compose.yml -f deploy/docker-compose.local.yml --profile bundled-db ps

docker compose --env-file .env.local -p panelsage-local \
  -f docker-compose.yml -f deploy/docker-compose.local.yml --profile bundled-db logs --tail=100 backend
```

停止本地服务并保留数据卷：

```bash
docker compose --env-file .env.local -p panelsage-local \
  -f docker-compose.yml -f deploy/docker-compose.local.yml --profile bundled-db down
```

本地启动方案使用开发判题模式，供运行受信任的练习代码。面向外部用户提供判题时，应配置独立的 Docker 隔离执行环境，见[开发与部署](#development)。

</details>

<a id="architecture"></a>

## 系统架构

```mermaid
flowchart TB
    User[求职者] --> Web[Next.js 工作台]
    Web --> API[FastAPI · 鉴权与会话接口]
    API --> Engine[面试引擎 · 状态与轮次预算]
    Engine --> Plan[规划与出题]
    Plan <--> Retrieval[GraphRAG · 种子解析与重排]
    Retrieval <--> MG[MG · 知识元数据图]
    Retrieval <--> SG[SG · 业务场景图]
    Engine --> Follow[追问决策]
    Engine --> Score[逐轮评分]
    Follow <--> TG[TG · 追问候选与采用轨迹]
    Follow --> Report[终评与逐轮报告]
    Score --> Report
    Engine --> Judge[代码执行与确定性判题]
    API --> Review[真实面试复盘]
    Review <--> MCP[MCP · 外部面试材料]
    Review --> Audio[时间转写 · 问题定位 · 人工校正]
    API --> DB[(PostgreSQL / SQLite)]
    Engine --> Checkpoint[Redis / 文件检查点]
    Plan --> LLM[OpenAI 兼容模型适配层]
    Retrieval --> LLM
    Follow --> LLM
    Score --> LLM
    Report --> LLM
    Review --> LLM
```

模型负责规划、语言组织、追问判断和评价；引擎负责状态流转、来源校验、重复检测与执行预算。题目、作答和报告持久化到数据库，MG / SG 使用不可变图快照，TG 保存追问候选及实际采用关系。

<a id="engineering"></a>

## 核心实现

### 1. Multi-Agent 编排与动态决策

将面试能力拆为职责明确的模型角色，由统一引擎组织调用：

| 角色 | 输入与职责 |
|---|---|
| **Planner · 规划** | 根据简历、目标岗位、JD、练习形态和召回素材分配题量与主题。 |
| **Interviewer · 出题** | 将题签和项目素材转化为具体问题，按主问与追问顺序推进。 |
| **Follow-up · 追问** | 根据最新回答判断是否有尚未覆盖的缺口，并给出下一问、参考答案和来源依据。 |
| **Evaluator · 评分** | 依据当场回答独立生成分数、亮点与不足，与追问决策并行执行。 |
| **Reporter · 终评** | 汇总真实问答与逐轮评分，生成总评、能力维度及逐题复盘。 |

模型输出进入执行前，运行层会检查角色结果结构、当前阶段、题号、追问次数、轮次预算和重复考点。作答在会话副本上推进，失败时不消耗调用方的内存轮次；提交幂等与会话版本校验处理重复请求和状态冲突。

追问来源区分召回题、当前链、历史 TG 与自由追问。链来源必须指向本轮实际展示的 ID，并附带来自最新回答的逐字证据；当前链与历史内容相似时，不自动改记为历史采用。

代码入口：[面试引擎](backend/app/services/interviewer_engine/engine.py) · [答题执行](backend/app/services/interviewer_engine/runtime.py) · [提交幂等](backend/app/services/interview_operations.py)

### 2. GraphRAG 三图与双路召回

同一技术栈在不同业务中对应不同考察点。系统从项目描述中分别提取业务场景与知识点锚点，将场景题和技术题放入同一候选流程：

```mermaid
flowchart LR
    P[项目画像与练习重点] --> Seed[场景 / 知识点锚点]
    Seed --> S[SG · 场景路有界 BFS]
    Seed --> M[MG · 知识路有界 BFS]
    S --> Merge[身份与内容去重]
    M --> Merge
    Merge --> Quota[岗位过滤 · 企业优先 · 通道配额]
    Quota --> Rank[LLM Rerank · 候选 ID 校验]
    Rank --> Q[备题参考与面试题单]
    Rank --> Evidence[项目诊断与选题溯源]
```

| 图谱 | 组织内容 | 使用方式 |
|---|---|---|
| **MG · Metadata Graph** | 知识层级、题目考点与前置知识关系。 | 从知识种子扩展技术问题，保留参考答案与题目来源。 |
| **SG · Scene Graph** | 业务场景、场景边界、关联知识点与题目。 | 从项目业务约束切入召回，再与知识路合并重排。 |
| **TG · Trace Graph** | `intent / problem / when` 追问三元组、锚点挂载与采用顺序。 | 按项目锚点召回历史候选，仅由实际采用事件累计命中并建立 `OBSERVED_NEXT` 有向边。 |

默认 MG / SG 发布快照包含 **23,013 道题目、263 个知识点、56 个业务场景和 29,208 条关系**。加载时检查发布清单、数量及节点与边的 SHA-256；溯源页仅在两个发布散列均匹配时补全同版快照题名，缺失证据时保留已有记录与 ID。

TG 结合曝光、命中反馈和冷节点过滤管理候选，低样本节点继续保留。历史候选被召回不等于被采用，题目参考路径也不等于当场实际问法，两类信息分别记录。

代码入口：[检索运行层](backend/app/services/graph_retrieval_runtime.py) · [快照校验](backend/app/services/graph_snapshot.py) · [TG 存储](backend/app/services/tg_graph.py) · [溯源装配](backend/app/services/retrieval_provenance.py)

### 3. MCP 工具扩展与确定性执行

**外部材料接入。** MCP 客户端通过 Streamable HTTP 进行工具发现与调用，支持 OAuth / Bearer 鉴权，将外部面试记录接入逐题分析流程。

**在线判题。** 代码执行与正确性判断分离：执行器负责运行，判题器通过参考解随机对拍与性能测试给出结果，LLM 补充代码质量点评。支持四种语言，内置 6 道可判题算法题。生产隔离执行器为每次请求创建独立容器，配置网络禁用、只读文件系统、非 root 用户及资源限制；隔离环境不可用时拒绝执行。

**逐题回放。** 语音转写产生带时间的片段，模型只选择片段 ID 并提供原文依据，起止时间由后端派生。无效范围被拒绝，人工校正优先保留；保存前核对录音内容与回放版本，冲突返回 409。无法确定的问题允许保持未定位，用户可手动修正。

代码入口：[MCP 客户端](backend/app/services/mcp_minutes.py) · [判题器](backend/app/services/code_judger.py) · [隔离执行器](backend/app/services/code_sandbox.py) · [回放接口](backend/app/api/recording_replay.py)

<a id="evaluation"></a>

## 实测结果

以下为 **2026-12-24 固定版本的本地受控评测**。耗时使用既有问答，检索使用虚拟项目及双轮盲态 AI 标注；历史测量不自动代表后续代码版本或真实用户总体表现。

| 评测项 | 对照与样本 | 结果 |
|---|---|---|
| **追问决策＋评分阶段耗时** | 6 组固定问答、18 组串并行配对，17 组有效、1 组失败。 | 均值 **24.80s → 14.67s**，降低 **40.83%**；输入分组 bootstrap 95% 区间为 9.22%～65.94%。 |
| **候选池 nDCG@10** | 16 个虚拟项目、48 条查询、7,080 题共同语料；2,372 个候选完成双轮 AI 标注及分歧仲裁。 | BGE 向量基线 **0.4942**，GraphRAG **0.7324**，相对提升 **48.22%**。 |

耗时仅覆盖追问决策与评分，不包含整轮出题、报告与持久化。检索是完整图路径与纯向量基线的比较，图路径额外使用模型和图结构；3 个测试项目出现 nDCG@10 退化。候选池指标不等于全语料 Recall，AI 标注不等于人工金标。

完整的协议、置信区间、Token 用量、失败及 TG 结果见[评测摘要](evaluation/RESULTS.md)；复现方法见[评测说明](evaluation/README.md)与[冻结协议](evaluation/PROTOCOL.md)。

## 技术栈与目录

完整的模块分层、调用关系、部署图和接口索引见 [架构与接口映射](ARCHITECTURE.md)。

| 层次 | 技术 |
|---|---|
| 前端交互 | Next.js 16、React 19、TypeScript、Tailwind CSS v4、Monaco Editor |
| 后端与编排 | Python 3.11+、FastAPI、Pydantic、多角色模型调用、SSE、WebSocket |
| 图检索 | MG / SG ZIP＋JSONL 快照、内存图索引、有界 BFS、LLM Rerank、TG 文件存储 |
| 数据与恢复 | SQLAlchemy、PostgreSQL / SQLite、Redis、文件检查点 |
| 模型与材料 | OpenAI 兼容接口、MCP Streamable HTTP、PyMuPDF、faster-whisper、edge-tts |
| 报告与交付 | python-docx、fpdf2、Docker Compose、Nginx、GitHub Actions |

```text
PanelSage/
├── backend/
│   ├── app/api/                    鉴权、面试、判题、复盘与回放接口
│   ├── app/services/
│   │   ├── interviewer_engine/     备题、追问、评分、状态推进与终评
│   │   ├── graph_retrieval_runtime.py
│   │   ├── tg_graph.py
│   │   ├── mcp_minutes.py
│   │   ├── code_judger.py
│   │   └── recording_replay.py
│   ├── graph/                      运行图快照
│   ├── bundled/                    示例简历、算法题、参考解与生成器
│   ├── checks/                     功能与运行时回归检查
│   └── sandbox/                    独立判题容器
├── frontend/                       工作台、面试、代码编辑与逐题复盘
├── evaluation/                     冻结样本、向量基线与评测工具
├── deploy/                         Compose、Nginx 与运维脚本
└── .github/workflows/              构建及契约检查
```

<a id="development"></a>

## 开发与部署

### 本地源码开发

准备 **Python 3.11+、Node.js 20.9+**。在项目根目录打开终端，启动后端：

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload --host 127.0.0.1 --port 8001
```

另开终端，在项目根目录启动前端：

```bash
cd frontend
npm ci
cp .env.example .env.local
npm run dev
```

访问 **[http://localhost:3000](http://localhost:3000)**。Windows 原生 PowerShell 使用 `python -m venv .venv`、`.\.venv\Scripts\Activate.ps1` 激活环境，复制文件可使用 `Copy-Item`。Java / C++ / Go 本地判题还需安装对应编译器。

### 常用配置

| 配置 | 作用 |
|---|---|
| `DATABASE_URL` | 配置 PostgreSQL 或 SQLite。 |
| `JWT_SECRET` | 登录令牌与模型密钥加密使用的持久密钥；已有数据使用期间应保持稳定。 |
| `REDIS_URL` | 启用 Redis 检查点；未配置或不可用时使用文件路径。 |
| `GRAPH_RETRIEVAL_ENABLED` / `GRAPH_RERANK_ENABLED` | 控制图检索与模型重排。 |
| `WHISPER_MODEL` | 选择音频转写模型，首次使用需要下载。 |
| `MINUTES_MCP_URL` | 配置面试记录 MCP 服务地址。 |
| `CODE_RUNNER_BACKEND` / `CODE_RUNNER_IMAGE` | 选择代码执行方式与隔离判题镜像。 |

模型服务优先在网页“模型设置”按账号配置。环境变量与部署说明见 [backend/.env.example](backend/.env.example) 和 [deploy/env.example](deploy/env.example)。

### 生产部署

```bash
cp deploy/env.example .env
# 编辑 .env：设置 JWT_SECRET、数据库密码、模型服务及访问域名
docker compose --profile bundled-db up -d --build
```

Nginx 统一代理前端、API 和 WebSocket，健康检查为 `/api/health` 与 `/api/ready`。生产判题需要额外配置独立 Docker 执行环境、镜像和连接方式，默认 Compose 启动不等于沙箱已就绪。

相关入口：[HTTPS 配置](deploy/docker-compose.https.yml) · [判题镜像](backend/sandbox/Dockerfile) · [Rootless 判题环境脚本](deploy/ops/setup-rootless-judge.sh) · [更新脚本](deploy/update.sh)

### 检查与回归

前端检查，在项目根目录执行：

```bash
cd frontend
npm ci
npm run typecheck
npm run build
```

安装后端依赖后，在新的终端执行：

```bash
cd backend
python -m unittest discover -s checks -v
python scripts/check_graph_release.py
```

离线评测的无模型调用契约检查，在项目根目录执行：

```bash
PYTHONPATH=backend python -m unittest evaluation.test_contracts -v
```

Windows PowerShell 可先设置 `$env:PYTHONPATH="backend"` 再运行同一测试模块。评测检查需要 NumPy；正式向量评测还使用 ONNX Runtime 与 tokenizers，依赖及模型准备见[评测说明](evaluation/README.md)。

GitHub Actions 配置包含前后端构建、契约回归、图快照校验与 Compose 联调。检查覆盖范围见[主线验证记录](MAIN_INTEGRATION.md)；详细的溯源与回放使用方式见[功能说明](EXTENSIONS.md)。

## 常见问题

**没有个人简历能体验吗？** 可以。开练页提供内置双项目示例简历，支持先预览再启用。

**能接入自己的模型服务吗？** 可以。选择自定义 OpenAI 兼容服务，填写服务商提供的接口地址、准确模型 ID 和 API Key；配置保存成功不代表服务端模型一定可用，实际调用仍需服务支持。

**为什么报告缺少某些题目的溯源信息？** 展示依赖本场保存的诊断与同版本快照。历史记录没有保存相关字段，或快照校验不匹配时，不会用新检索结果补写成历史事实。

**逐题定位一定准确吗？** 时间边界来自转写片段，语义关联由模型完成。定位不确定或不符合原文约束时可保持未定位，并支持人工修正；文本记录没有音频时仍可查看复盘，但无法播放。

**用量中的零费用代表免费吗？** 不代表。Token 以服务返回的 usage 为依据，自定义服务价格未配置时无法准确换算费用，实际费用以服务商账单为准。

## 交流与许可

欢迎通过 [Issues](https://github.com/Zhangqs9936/PanelSage/issues) 反馈问题。提交复现信息时，请说明运行方式、操作步骤和预期结果，并移除日志中的凭据与个人材料。

本项目采用 [MIT 许可证](LICENSE)。
