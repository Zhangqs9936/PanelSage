# 主线集成与验证记录

## 纳入范围

- `fix/local-bootstrap`（`5bc87e2`）：模型密钥URL-safe编码、请求级终评预算与操作有效期、PDF字体及换行修复，5项回归检查。
- `feat/retrieval-replay`（`722f756`）：GraphRAG只读选题溯源、录音逐题定位和人工校正，保留原页面与接口。
- `fix/interview-decision-contracts`（`0a98af3`）：失败不消耗内存会话轮次、角色结构与实际展示来源校验。没有历史优先选择策略，也不凭内容相似重标历史采用。
- `feat/local-evaluation`（`06cc48c`）：独立评测脚本、冻结协议及合成样本，新增公开摘要见[evaluation/RESULTS.md](evaluation/RESULTS.md)。

上述分支分别合并，保留原始提交。未删除历史模块或结果。`feat/tg-source-validation`（`ce38503`）保留实验代码与结论，未合入主线；候选连接失败增加，未通过冻结验收。

## 合并后验证

| 验证 | 结果与边界 |
|---|---|
| 标准后端镜像 | 从`backend/Dockerfile`完整构建成功，未使用历史扩展覆盖镜像作为构建底层 |
| 标准前端镜像 | 从`frontend/Dockerfile`完整生产构建成功 |
| 后端回归 | 新镜像运行38项bootstrap、扩展API与面试决策契约检查全部通过；数据库及TG使用临时测试数据，不调用模型 |
| 离线评测契约 | 13项通过，不调用远端模型 |
| 图谱发布校验 | `backend/scripts/check_graph_release.py`通过；保留快照自身的语义审查状态，不将完整性检查称为语义质量保证 |
| 静态Demo | TypeScript检查与`NEXT_PUBLIC_DEMO_MODE=1 NEXT_PUBLIC_BASE_PATH=/PanelSage`构建通过；一次临时依赖符号链接方式被Turbopack拒绝，改为复制依赖后通过，未因此改产品代码 |
| 真实HTTP | 独立网络、空SQLite数据库及Redis容器：前端首页、API代理、health/ready、注册、测试模型配置保存读取与数据库解密、2项目示例简历、文本复盘及回放读取、页面访问、未授权401/不存在404通过；OpenAPI共93条HTTP路径 |
| 检查点与WS | 独立Redis检查点写入/读取/TTL，以及无效token的WebSocket401通过 |
| 原服务 | 未重新部署或修改现有8080及3002服务和用户数据；本轮验收容器仅为临时环境 |

本轮未调用真实模型、未重跑效果实验，未复做真实音频转写或生产沙箱隔离验收；这些历史证据与边界分别见`EXTENSIONS.md`及`evaluation/RESULTS.md`。主线来源提示词修复不继承未经复测的历史性能结论。GitHub CI新增契约回归步骤，未来合并自动检查这些契约。

## 使用与回退

根目录README快速开始已指向本fork。按现有`deploy/start-local.sh`从当前源码构建即可获得新增功能，不依赖历史机器镜像。现有数据卷会保留，部署前应按正常运维流程备份；本次仅更新仓库主线，不执行已有服务升级。

各修复与功能分支保留；如需回退，通过新的revert提交撤回指定合并，不重写远端历史、不删除数据表或历史结果。原始日志、数据库、模型文件和评测输出仍在本地忽略目录，不加入Git。
