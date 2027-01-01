# 源码清单与阅读边界

基准：`444ef5d6670f60fa3036e60b6596a9928ebdb27a`；Git 跟踪文件 347 个。

此清单记录静态扫描覆盖，不等同于每行代码均经过人工正确性审查。

- Python：逐文件读取、AST 解析、符号／调用／路由提取。
- TypeScript / TSX：逐文件读取、依赖／导出／接口字面量提取；架构关键路径另行对照源代码。
- 配置、脚本、测试、文档：纳入清单，按与架构的关联读取。
- 锁文件、静态内容和二进制：记录依赖或元数据；不将其等同于运行时模块。
- 原有工作树未提交修改、其他实验分支、远程部署的实际状态：不属于本提交架构基准。

完整 SHA-256、行数、Python 符号／调用和 TypeScript 依赖见 `source-index.json`。

| 文件 | 行数／字节 | 结构扫描 |
|---|---:|---|
| [.gitattributes](../.gitattributes) | 8 | 文本清单 |
| [.github/workflows/ci.yml](../.github/workflows/ci.yml) | 241 | 文本清单 |
| [.github/workflows/pages.yml](../.github/workflows/pages.yml) | 55 | 文本清单 |
| [.gitignore](../.gitignore) | 80 | 文本清单 |
| [EXTENSIONS.md](../EXTENSIONS.md) | 134 | 文本清单 |
| [INTERVIEW_DECISION_CHANGES.md](../INTERVIEW_DECISION_CHANGES.md) | 55 | 文本清单 |
| [LICENSE](../LICENSE) | 21 | 文本清单 |
| [MAIN_INTEGRATION.md](../MAIN_INTEGRATION.md) | 32 | 文本清单 |
| [README.md](../README.md) | 352 | 文本清单 |
| [assets/guide/gifts/stage01-bagu-cheatsheet.md](../assets/guide/gifts/stage01-bagu-cheatsheet.md) | 500 | 文本清单 |
| [assets/guide/gifts/stage02-project-deepdive.pdf](../assets/guide/gifts/stage02-project-deepdive.pdf) | 138577 B | 二进制元数据 |
| [assets/guide/gifts/stage03-question-pack.md](../assets/guide/gifts/stage03-question-pack.md) | 735 | 文本清单 |
| [assets/guide/gifts/stage04-ai-prompts.md](../assets/guide/gifts/stage04-ai-prompts.md) | 1149 | 文本清单 |
| [assets/guide/gifts/stage04-ai-prompts.pdf](../assets/guide/gifts/stage04-ai-prompts.pdf) | 2394970 B | 二进制元数据 |
| [assets/guide/gifts/stage05-56-scenes.md](../assets/guide/gifts/stage05-56-scenes.md) | 1005 | 文本清单 |
| [assets/guide/gifts/stage07-coding-checklist.md](../assets/guide/gifts/stage07-coding-checklist.md) | 214 | 文本清单 |
| [assets/guide/gifts/stage08-graph-atlas.md](../assets/guide/gifts/stage08-graph-atlas.md) | 748 | 文本清单 |
| [assets/guide/index.html](../assets/guide/index.html) | 5096 | 文本清单 |
| [assets/guide/milestones.json](../assets/guide/milestones.json) | 133 | 文本清单 |
| [assets/guide/panelsage.svg](../assets/guide/panelsage.svg) | 6 | 文本清单 |
| [assets/guide/previews/lv2-preview.webp](../assets/guide/previews/lv2-preview.webp) | 17230 B | 二进制元数据 |
| [assets/guide/previews/lv4-preview.webp](../assets/guide/previews/lv4-preview.webp) | 63552 B | 二进制元数据 |
| [assets/readme/banner.jpg](../assets/readme/banner.jpg) | 286402 B | 二进制元数据 |
| [assets/readme/btn-demo.svg](../assets/readme/btn-demo.svg) | 25 | 文本清单 |
| [assets/readme/btn-guide.svg](../assets/readme/btn-guide.svg) | 27 | 文本清单 |
| [assets/readme/diagrams/01.png](../assets/readme/diagrams/01.png) | 463423 B | 二进制元数据 |
| [assets/readme/diagrams/02.png](../assets/readme/diagrams/02.png) | 775135 B | 二进制元数据 |
| [assets/readme/diagrams/03.png](../assets/readme/diagrams/03.png) | 668254 B | 二进制元数据 |
| [assets/readme/diagrams/04.png](../assets/readme/diagrams/04.png) | 545228 B | 二进制元数据 |
| [assets/readme/diagrams/05.png](../assets/readme/diagrams/05.png) | 614214 B | 二进制元数据 |
| [assets/readme/diagrams/06.png](../assets/readme/diagrams/06.png) | 510235 B | 二进制元数据 |
| [assets/readme/panelsage-banner.svg](../assets/readme/panelsage-banner.svg) | 63 | 文本清单 |
| [assets/readme/screenshots/coding.jpg](../assets/readme/screenshots/coding.jpg) | 116818 B | 二进制元数据 |
| [assets/readme/screenshots/dashboard.jpg](../assets/readme/screenshots/dashboard.jpg) | 125868 B | 二进制元数据 |
| [assets/readme/screenshots/homepage.jpg](../assets/readme/screenshots/homepage.jpg) | 141125 B | 二进制元数据 |
| [assets/readme/screenshots/interview-followup.jpg](../assets/readme/screenshots/interview-followup.jpg) | 111974 B | 二进制元数据 |
| [assets/readme/screenshots/interview-new.jpg](../assets/readme/screenshots/interview-new.jpg) | 121912 B | 二进制元数据 |
| [assets/readme/screenshots/minutes.jpg](../assets/readme/screenshots/minutes.jpg) | 140073 B | 二进制元数据 |
| [assets/readme/screenshots/report.jpg](../assets/readme/screenshots/report.jpg) | 112431 B | 二进制元数据 |
| [backend/.dockerignore](../backend/.dockerignore) | 21 | 文本清单 |
| [backend/.env.example](../backend/.env.example) | 68 | 文本清单 |
| [backend/Dockerfile](../backend/Dockerfile) | 30 | 文本清单 |
| [backend/app/__init__.py](../backend/app/__init__.py) | 0 | Python AST |
| [backend/app/api/__init__.py](../backend/app/api/__init__.py) | 0 | Python AST |
| [backend/app/api/admin.py](../backend/app/api/admin.py) | 138 | Python AST |
| [backend/app/api/auth.py](../backend/app/api/auth.py) | 139 | Python AST |
| [backend/app/api/code.py](../backend/app/api/code.py) | 170 | Python AST |
| [backend/app/api/daily.py](../backend/app/api/daily.py) | 17 | Python AST |
| [backend/app/api/deps.py](../backend/app/api/deps.py) | 49 | Python AST |
| [backend/app/api/feedback.py](../backend/app/api/feedback.py) | 75 | Python AST |
| [backend/app/api/feishu.py](../backend/app/api/feishu.py) | 44 | Python AST |
| [backend/app/api/interview.py](../backend/app/api/interview.py) | 1351 | Python AST |
| [backend/app/api/interview_ws.py](../backend/app/api/interview_ws.py) | 156 | Python AST |
| [backend/app/api/meta.py](../backend/app/api/meta.py) | 60 | Python AST |
| [backend/app/api/minutes.py](../backend/app/api/minutes.py) | 559 | Python AST |
| [backend/app/api/observability.py](../backend/app/api/observability.py) | 23 | Python AST |
| [backend/app/api/recording_replay.py](../backend/app/api/recording_replay.py) | 191 | Python AST |
| [backend/app/api/resume.py](../backend/app/api/resume.py) | 688 | Python AST |
| [backend/app/api/retrieval_provenance.py](../backend/app/api/retrieval_provenance.py) | 17 | Python AST |
| [backend/app/api/settings.py](../backend/app/api/settings.py) | 186 | Python AST |
| [backend/app/api/voice.py](../backend/app/api/voice.py) | 86 | Python AST |
| [backend/app/cli/__init__.py](../backend/app/cli/__init__.py) | 1 | Python AST |
| [backend/app/cli/feishu_interview_bot.py](../backend/app/cli/feishu_interview_bot.py) | 40 | Python AST |
| [backend/app/config.py](../backend/app/config.py) | 118 | Python AST |
| [backend/app/db.py](../backend/app/db.py) | 50 | Python AST |
| [backend/app/db_migrate.py](../backend/app/db_migrate.py) | 100 | Python AST |
| [backend/app/main.py](../backend/app/main.py) | 175 | Python AST |
| [backend/app/manage_admin.py](../backend/app/manage_admin.py) | 25 | Python AST |
| [backend/app/middleware/load_alert_middleware.py](../backend/app/middleware/load_alert_middleware.py) | 69 | Python AST |
| [backend/app/middleware/trace_middleware.py](../backend/app/middleware/trace_middleware.py) | 28 | Python AST |
| [backend/app/models/__init__.py](../backend/app/models/__init__.py) | 39 | Python AST |
| [backend/app/models/admin.py](../backend/app/models/admin.py) | 38 | Python AST |
| [backend/app/models/daily.py](../backend/app/models/daily.py) | 26 | Python AST |
| [backend/app/models/feedback.py](../backend/app/models/feedback.py) | 21 | Python AST |
| [backend/app/models/interview.py](../backend/app/models/interview.py) | 108 | Python AST |
| [backend/app/models/llm_usage.py](../backend/app/models/llm_usage.py) | 43 | Python AST |
| [backend/app/models/minutes.py](../backend/app/models/minutes.py) | 60 | Python AST |
| [backend/app/models/recording_replay.py](../backend/app/models/recording_replay.py) | 23 | Python AST |
| [backend/app/models/resume.py](../backend/app/models/resume.py) | 59 | Python AST |
| [backend/app/models/tag_mismatch.py](../backend/app/models/tag_mismatch.py) | 32 | Python AST |
| [backend/app/models/user.py](../backend/app/models/user.py) | 25 | Python AST |
| [backend/app/observability/metrics.py](../backend/app/observability/metrics.py) | 70 | Python AST |
| [backend/app/observability/node_trace.py](../backend/app/observability/node_trace.py) | 84 | Python AST |
| [backend/app/observability/safe_files.py](../backend/app/observability/safe_files.py) | 52 | Python AST |
| [backend/app/observability/trace_context.py](../backend/app/observability/trace_context.py) | 28 | Python AST |
| [backend/app/prompts/interview.py](../backend/app/prompts/interview.py) | 269 | Python AST |
| [backend/app/prompts/resume.py](../backend/app/prompts/resume.py) | 25 | Python AST |
| [backend/app/repositories/__init__.py](../backend/app/repositories/__init__.py) | 1 | Python AST |
| [backend/app/repositories/admin.py](../backend/app/repositories/admin.py) | 203 | Python AST |
| [backend/app/repositories/admin_analytics.py](../backend/app/repositories/admin_analytics.py) | 65 | Python AST |
| [backend/app/schemas/__init__.py](../backend/app/schemas/__init__.py) | 0 | Python AST |
| [backend/app/schemas/admin.py](../backend/app/schemas/admin.py) | 196 | Python AST |
| [backend/app/schemas/api.py](../backend/app/schemas/api.py) | 92 | Python AST |
| [backend/app/schemas/auth.py](../backend/app/schemas/auth.py) | 36 | Python AST |
| [backend/app/schemas/feedback.py](../backend/app/schemas/feedback.py) | 16 | Python AST |
| [backend/app/schemas/interview.py](../backend/app/schemas/interview.py) | 94 | Python AST |
| [backend/app/schemas/resume.py](../backend/app/schemas/resume.py) | 129 | Python AST |
| [backend/app/services/__init__.py](../backend/app/services/__init__.py) | 0 | Python AST |
| [backend/app/services/admin_analytics_service.py](../backend/app/services/admin_analytics_service.py) | 232 | Python AST |
| [backend/app/services/admin_review_service.py](../backend/app/services/admin_review_service.py) | 100 | Python AST |
| [backend/app/services/admin_service.py](../backend/app/services/admin_service.py) | 197 | Python AST |
| [backend/app/services/admin_trace_service.py](../backend/app/services/admin_trace_service.py) | 86 | Python AST |
| [backend/app/services/alert_throttle.py](../backend/app/services/alert_throttle.py) | 41 | Python AST |
| [backend/app/services/auth_service.py](../backend/app/services/auth_service.py) | 63 | Python AST |
| [backend/app/services/b_lane_query.py](../backend/app/services/b_lane_query.py) | 190 | Python AST |
| [backend/app/services/billing.py](../backend/app/services/billing.py) | 125 | Python AST |
| [backend/app/services/client_errors.py](../backend/app/services/client_errors.py) | 41 | Python AST |
| [backend/app/services/code_judger.py](../backend/app/services/code_judger.py) | 238 | Python AST |
| [backend/app/services/code_lang.py](../backend/app/services/code_lang.py) | 641 | Python AST |
| [backend/app/services/code_process.py](../backend/app/services/code_process.py) | 88 | Python AST |
| [backend/app/services/code_runner.py](../backend/app/services/code_runner.py) | 540 | Python AST |
| [backend/app/services/code_sandbox.py](../backend/app/services/code_sandbox.py) | 72 | Python AST |
| [backend/app/services/code_worker.py](../backend/app/services/code_worker.py) | 31 | Python AST |
| [backend/app/services/create_timing_log.py](../backend/app/services/create_timing_log.py) | 81 | Python AST |
| [backend/app/services/creation_recovery.py](../backend/app/services/creation_recovery.py) | 35 | Python AST |
| [backend/app/services/daily_question.py](../backend/app/services/daily_question.py) | 201 | Python AST |
| [backend/app/services/feishu_channel.py](../backend/app/services/feishu_channel.py) | 204 | Python AST |
| [backend/app/services/feishu_cli.py](../backend/app/services/feishu_cli.py) | 134 | Python AST |
| [backend/app/services/feishu_dispatch.py](../backend/app/services/feishu_dispatch.py) | 80 | Python AST |
| [backend/app/services/feishu_events.py](../backend/app/services/feishu_events.py) | 193 | Python AST |
| [backend/app/services/feishu_interview_runtime.py](../backend/app/services/feishu_interview_runtime.py) | 445 | Python AST |
| [backend/app/services/feishu_notify.py](../backend/app/services/feishu_notify.py) | 163 | Python AST |
| [backend/app/services/feishu_oauth.py](../backend/app/services/feishu_oauth.py) | 207 | Python AST |
| [backend/app/services/feishu_openapi.py](../backend/app/services/feishu_openapi.py) | 89 | Python AST |
| [backend/app/services/feishu_orchestrator.py](../backend/app/services/feishu_orchestrator.py) | 554 | Python AST |
| [backend/app/services/feishu_ws.py](../backend/app/services/feishu_ws.py) | 106 | Python AST |
| [backend/app/services/graph_reranker.py](../backend/app/services/graph_reranker.py) | 43 | Python AST |
| [backend/app/services/graph_retrieval.py](../backend/app/services/graph_retrieval.py) | 527 | Python AST |
| [backend/app/services/graph_retrieval_runtime.py](../backend/app/services/graph_retrieval_runtime.py) | 337 | Python AST |
| [backend/app/services/graph_seed_resolver.py](../backend/app/services/graph_seed_resolver.py) | 125 | Python AST |
| [backend/app/services/graph_snapshot.py](../backend/app/services/graph_snapshot.py) | 47 | Python AST |
| [backend/app/services/growth.py](../backend/app/services/growth.py) | 562 | Python AST |
| [backend/app/services/interview_operations.py](../backend/app/services/interview_operations.py) | 157 | Python AST |
| [backend/app/services/interviewer_engine/__init__.py](../backend/app/services/interviewer_engine/__init__.py) | 69 | Python AST |
| [backend/app/services/interviewer_engine/bagu.py](../backend/app/services/interviewer_engine/bagu.py) | 382 | Python AST |
| [backend/app/services/interviewer_engine/constants.py](../backend/app/services/interviewer_engine/constants.py) | 84 | Python AST |
| [backend/app/services/interviewer_engine/context.py](../backend/app/services/interviewer_engine/context.py) | 415 | Python AST |
| [backend/app/services/interviewer_engine/engine.py](../backend/app/services/interviewer_engine/engine.py) | 193 | Python AST |
| [backend/app/services/interviewer_engine/guards.py](../backend/app/services/interviewer_engine/guards.py) | 398 | Python AST |
| [backend/app/services/interviewer_engine/planning.py](../backend/app/services/interviewer_engine/planning.py) | 949 | Python AST |
| [backend/app/services/interviewer_engine/report.py](../backend/app/services/interviewer_engine/report.py) | 320 | Python AST |
| [backend/app/services/interviewer_engine/retrieval.py](../backend/app/services/interviewer_engine/retrieval.py) | 794 | Python AST |
| [backend/app/services/interviewer_engine/runtime.py](../backend/app/services/interviewer_engine/runtime.py) | 512 | Python AST |
| [backend/app/services/job_roles.py](../backend/app/services/job_roles.py) | 437 | Python AST |
| [backend/app/services/knowledge_retrieval.py](../backend/app/services/knowledge_retrieval.py) | 795 | Python AST |
| [backend/app/services/llm/client.py](../backend/app/services/llm/client.py) | 319 | Python AST |
| [backend/app/services/llm/manager.py](../backend/app/services/llm/manager.py) | 202 | Python AST |
| [backend/app/services/llm_alert.py](../backend/app/services/llm_alert.py) | 62 | Python AST |
| [backend/app/services/llm_usage_stats.py](../backend/app/services/llm_usage_stats.py) | 107 | Python AST |
| [backend/app/services/mcp_minutes.py](../backend/app/services/mcp_minutes.py) | 658 | Python AST |
| [backend/app/services/project_cross.py](../backend/app/services/project_cross.py) | 302 | Python AST |
| [backend/app/services/question_bank.py](../backend/app/services/question_bank.py) | 170 | Python AST |
| [backend/app/services/question_bank_editor.py](../backend/app/services/question_bank_editor.py) | 120 | Python AST |
| [backend/app/services/recall_boost.py](../backend/app/services/recall_boost.py) | 74 | Python AST |
| [backend/app/services/recording_replay.py](../backend/app/services/recording_replay.py) | 99 | Python AST |
| [backend/app/services/redis_client.py](../backend/app/services/redis_client.py) | 25 | Python AST |
| [backend/app/services/report_export.py](../backend/app/services/report_export.py) | 121 | Python AST |
| [backend/app/services/report_pdf.py](../backend/app/services/report_pdf.py) | 114 | Python AST |
| [backend/app/services/resume_analysis.py](../backend/app/services/resume_analysis.py) | 33 | Python AST |
| [backend/app/services/resume_analysis_export.py](../backend/app/services/resume_analysis_export.py) | 161 | Python AST |
| [backend/app/services/resume_review.py](../backend/app/services/resume_review.py) | 731 | Python AST |
| [backend/app/services/resume_service.py](../backend/app/services/resume_service.py) | 21 | Python AST |
| [backend/app/services/retrieval_provenance.py](../backend/app/services/retrieval_provenance.py) | 91 | Python AST |
| [backend/app/services/sample_resume.py](../backend/app/services/sample_resume.py) | 58 | Python AST |
| [backend/app/services/scene_tag_similarity.py](../backend/app/services/scene_tag_similarity.py) | 133 | Python AST |
| [backend/app/services/scratch_io.py](../backend/app/services/scratch_io.py) | 176 | Python AST |
| [backend/app/services/session_checkpoint.py](../backend/app/services/session_checkpoint.py) | 73 | Python AST |
| [backend/app/services/session_guard_log.py](../backend/app/services/session_guard_log.py) | 34 | Python AST |
| [backend/app/services/stt.py](../backend/app/services/stt.py) | 95 | Python AST |
| [backend/app/services/system_log.py](../backend/app/services/system_log.py) | 71 | Python AST |
| [backend/app/services/tag_mismatch_queue.py](../backend/app/services/tag_mismatch_queue.py) | 173 | Python AST |
| [backend/app/services/tg_graph.py](../backend/app/services/tg_graph.py) | 373 | Python AST |
| [backend/app/services/timed_transcription.py](../backend/app/services/timed_transcription.py) | 22 | Python AST |
| [backend/app/services/tts.py](../backend/app/services/tts.py) | 51 | Python AST |
| [backend/bundled/coding_problems.json](../backend/bundled/coding_problems.json) | 297 | 文本清单 |
| [backend/bundled/default-resume-preview.png](../backend/bundled/default-resume-preview.png) | 388068 B | 二进制元数据 |
| [backend/bundled/default-resume.json](../backend/bundled/default-resume.json) | 104 | 文本清单 |
| [backend/bundled/default-resume.pdf](../backend/bundled/default-resume.pdf) | 278771 B | 二进制元数据 |
| [backend/bundled/hot100.json](../backend/bundled/hot100.json) | 68 | 文本清单 |
| [backend/checks/copy_local_database.py](../backend/checks/copy_local_database.py) | 30 | Python AST |
| [backend/checks/test_bootstrap.py](../backend/checks/test_bootstrap.py) | 74 | Python AST |
| [backend/checks/test_extensions.py](../backend/checks/test_extensions.py) | 258 | Python AST |
| [backend/checks/test_interview_decisions.py](../backend/checks/test_interview_decisions.py) | 312 | Python AST |
| [backend/checks/verify_local_extensions.py](../backend/checks/verify_local_extensions.py) | 130 | Python AST |
| [backend/checks/verify_local_main_flow.py](../backend/checks/verify_local_main_flow.py) | 93 | Python AST |
| [backend/data/companies.json](../backend/data/companies.json) | 33 | 文本清单 |
| [backend/data/job_roles.json](../backend/data/job_roles.json) | 112 | 文本清单 |
| [backend/data/llm_providers.json](../backend/data/llm_providers.json) | 222 | 文本清单 |
| [backend/data/project_scenes.json](../backend/data/project_scenes.json) | 39 | 文本清单 |
| [backend/graph/general-question-approvals.json](../backend/graph/general-question-approvals.json) | 15 | 文本清单 |
| [backend/graph/mgkg-45033-active-v1.zip](../backend/graph/mgkg-45033-active-v1.zip) | 6823361 B | 二进制元数据 |
| [backend/requirements.txt](../backend/requirements.txt) | 18 | 文本清单 |
| [backend/sandbox/Dockerfile](../backend/sandbox/Dockerfile) | 15 | 文本清单 |
| [backend/scripts/check_graph_release.py](../backend/scripts/check_graph_release.py) | 37 | Python AST |
| [backend/scripts/health_watchdog.py](../backend/scripts/health_watchdog.py) | 100 | Python AST |
| [deploy/Dockerfile.extensions-frontend-local](../deploy/Dockerfile.extensions-frontend-local) | 10 | 文本清单 |
| [deploy/Dockerfile.extensions-local](../deploy/Dockerfile.extensions-local) | 12 | 文本清单 |
| [deploy/docker-compose.https.yml](../deploy/docker-compose.https.yml) | 25 | 文本清单 |
| [deploy/docker-compose.local.yml](../deploy/docker-compose.local.yml) | 8 | 文本清单 |
| [deploy/env.example](../deploy/env.example) | 52 | 文本清单 |
| [deploy/nginx.conf](../deploy/nginx.conf) | 44 | 文本清单 |
| [deploy/nginx.https.conf](../deploy/nginx.https.conf) | 91 | 文本清单 |
| [deploy/ops/panelsage-backup](../deploy/ops/panelsage-backup) | 22 | 文本清单 |
| [deploy/ops/panelsage-backup.service](../deploy/ops/panelsage-backup.service) | 11 | 文本清单 |
| [deploy/ops/panelsage-backup.timer](../deploy/ops/panelsage-backup.timer) | 10 | 文本清单 |
| [deploy/ops/panelsage-healthcheck](../deploy/ops/panelsage-healthcheck) | 16 | 文本清单 |
| [deploy/ops/panelsage-healthcheck.service](../deploy/ops/panelsage-healthcheck.service) | 8 | 文本清单 |
| [deploy/ops/panelsage-healthcheck.timer](../deploy/ops/panelsage-healthcheck.timer) | 9 | 文本清单 |
| [deploy/ops/renew-hook](../deploy/ops/renew-hook) | 5 | 文本清单 |
| [deploy/ops/setup-rootless-judge.sh](../deploy/ops/setup-rootless-judge.sh) | 72 | 文本清单 |
| [deploy/start-extensions.ps1](../deploy/start-extensions.ps1) | 54 | 文本清单 |
| [deploy/start-local.sh](../deploy/start-local.sh) | 35 | 文本清单 |
| [deploy/update.sh](../deploy/update.sh) | 17 | 文本清单 |
| [docker-compose.yml](../docker-compose.yml) | 80 | 文本清单 |
| [evaluation/PROTOCOL.md](../evaluation/PROTOCOL.md) | 44 | 文本清单 |
| [evaluation/README.md](../evaluation/README.md) | 163 | 文本清单 |
| [evaluation/RESULTS.md](../evaluation/RESULTS.md) | 66 | 文本清单 |
| [evaluation/ai_review.py](../evaluation/ai_review.py) | 88 | Python AST |
| [evaluation/cases.py](../evaluation/cases.py) | 63 | Python AST |
| [evaluation/common.py](../evaluation/common.py) | 64 | Python AST |
| [evaluation/development_review.py](../evaluation/development_review.py) | 38 | Python AST |
| [evaluation/download-model.ps1](../evaluation/download-model.ps1) | 16 | 文本清单 |
| [evaluation/formal-suite.ps1](../evaluation/formal-suite.ps1) | 17 | 文本清单 |
| [evaluation/latency.py](../evaluation/latency.py) | 196 | Python AST |
| [evaluation/prepare.py](../evaluation/prepare.py) | 36 | Python AST |
| [evaluation/recorded_model.py](../evaluation/recorded_model.py) | 28 | Python AST |
| [evaluation/report.py](../evaluation/report.py) | 271 | Python AST |
| [evaluation/retrieval.py](../evaluation/retrieval.py) | 211 | Python AST |
| [evaluation/review.py](../evaluation/review.py) | 85 | Python AST |
| [evaluation/run-local.ps1](../evaluation/run-local.ps1) | 38 | 文本清单 |
| [evaluation/scoring.py](../evaluation/scoring.py) | 111 | Python AST |
| [evaluation/test_contracts.py](../evaluation/test_contracts.py) | 187 | Python AST |
| [evaluation/tg.py](../evaluation/tg.py) | 192 | Python AST |
| [evaluation/tg_review.py](../evaluation/tg_review.py) | 77 | Python AST |
| [evaluation/vector.py](../evaluation/vector.py) | 51 | Python AST |
| [frontend/.dockerignore](../frontend/.dockerignore) | 13 | 文本清单 |
| [frontend/.env.example](../frontend/.env.example) | 3 | 文本清单 |
| [frontend/.gitignore](../frontend/.gitignore) | 42 | 文本清单 |
| [frontend/AGENTS.md](../frontend/AGENTS.md) | 9 | 文本清单 |
| [frontend/CLAUDE.md](../frontend/CLAUDE.md) | 1 | 文本清单 |
| [frontend/Dockerfile](../frontend/Dockerfile) | 33 | 文本清单 |
| [frontend/app/(auth)/layout.tsx](../frontend/app/%28auth%29/layout.tsx) | 9 | TS 依赖与接口 |
| [frontend/app/(auth)/login/page.tsx](../frontend/app/%28auth%29/login/page.tsx) | 35 | TS 依赖与接口 |
| [frontend/app/(auth)/register/page.tsx](../frontend/app/%28auth%29/register/page.tsx) | 27 | TS 依赖与接口 |
| [frontend/app/admin/admin.module.css](../frontend/app/admin/admin.module.css) | 202 | 文本清单 |
| [frontend/app/admin/layout.tsx](../frontend/app/admin/layout.tsx) | 84 | TS 依赖与接口 |
| [frontend/app/admin/loading.tsx](../frontend/app/admin/loading.tsx) | 5 | TS 依赖与接口 |
| [frontend/app/admin/logs/page.tsx](../frontend/app/admin/logs/page.tsx) | 152 | TS 依赖与接口 |
| [frontend/app/admin/observability/page.tsx](../frontend/app/admin/observability/page.tsx) | 144 | TS 依赖与接口 |
| [frontend/app/admin/observability/sessions/[sessionId]/ClientPage.tsx](../frontend/app/admin/observability/sessions/%5BsessionId%5D/ClientPage.tsx) | 59 | TS 依赖与接口 |
| [frontend/app/admin/observability/sessions/[sessionId]/page.tsx](../frontend/app/admin/observability/sessions/%5BsessionId%5D/page.tsx) | 9 | TS 依赖与接口 |
| [frontend/app/admin/page.tsx](../frontend/app/admin/page.tsx) | 5 | TS 依赖与接口 |
| [frontend/app/admin/sessions/page.tsx](../frontend/app/admin/sessions/page.tsx) | 48 | TS 依赖与接口 |
| [frontend/app/admin/tag-mismatches/page.tsx](../frontend/app/admin/tag-mismatches/page.tsx) | 473 | TS 依赖与接口 |
| [frontend/app/admin/usage/page.tsx](../frontend/app/admin/usage/page.tsx) | 48 | TS 依赖与接口 |
| [frontend/app/admin/users/page.tsx](../frontend/app/admin/users/page.tsx) | 452 | TS 依赖与接口 |
| [frontend/app/auth/feishu/page.tsx](../frontend/app/auth/feishu/page.tsx) | 37 | TS 依赖与接口 |
| [frontend/app/dashboard/dashboard.module.css](../frontend/app/dashboard/dashboard.module.css) | 457 | 文本清单 |
| [frontend/app/dashboard/page.tsx](../frontend/app/dashboard/page.tsx) | 346 | TS 依赖与接口 |
| [frontend/app/feishu/page.tsx](../frontend/app/feishu/page.tsx) | 142 | TS 依赖与接口 |
| [frontend/app/globals.css](../frontend/app/globals.css) | 323 | 文本清单 |
| [frontend/app/growth/page.tsx](../frontend/app/growth/page.tsx) | 629 | TS 依赖与接口 |
| [frontend/app/help/page.tsx](../frontend/app/help/page.tsx) | 84 | TS 依赖与接口 |
| [frontend/app/history/page.tsx](../frontend/app/history/page.tsx) | 269 | TS 依赖与接口 |
| [frontend/app/home.module.css](../frontend/app/home.module.css) | 1030 | 文本清单 |
| [frontend/app/interview/[sessionId]/ClientPage.tsx](../frontend/app/interview/%5BsessionId%5D/ClientPage.tsx) | 729 | TS 依赖与接口 |
| [frontend/app/interview/[sessionId]/page.tsx](../frontend/app/interview/%5BsessionId%5D/page.tsx) | 9 | TS 依赖与接口 |
| [frontend/app/interview/new/new.module.css](../frontend/app/interview/new/new.module.css) | 86 | 文本清单 |
| [frontend/app/interview/new/page.tsx](../frontend/app/interview/new/page.tsx) | 1386 | TS 依赖与接口 |
| [frontend/app/layout.tsx](../frontend/app/layout.tsx) | 23 | TS 依赖与接口 |
| [frontend/app/minutes/[recordingId]/replay/ClientPage.tsx](../frontend/app/minutes/%5BrecordingId%5D/replay/ClientPage.tsx) | 134 | TS 依赖与接口 |
| [frontend/app/minutes/[recordingId]/replay/page.tsx](../frontend/app/minutes/%5BrecordingId%5D/replay/page.tsx) | 4 | TS 依赖与接口 |
| [frontend/app/minutes/page.tsx](../frontend/app/minutes/page.tsx) | 1476 | TS 依赖与接口 |
| [frontend/app/notifications/page.tsx](../frontend/app/notifications/page.tsx) | 115 | TS 依赖与接口 |
| [frontend/app/page.tsx](../frontend/app/page.tsx) | 738 | TS 依赖与接口 |
| [frontend/app/report/[sessionId]/ClientPage.tsx](../frontend/app/report/%5BsessionId%5D/ClientPage.tsx) | 588 | TS 依赖与接口 |
| [frontend/app/report/[sessionId]/page.tsx](../frontend/app/report/%5BsessionId%5D/page.tsx) | 9 | TS 依赖与接口 |
| [frontend/app/report/[sessionId]/retrieval/ClientPage.tsx](../frontend/app/report/%5BsessionId%5D/retrieval/ClientPage.tsx) | 68 | TS 依赖与接口 |
| [frontend/app/report/[sessionId]/retrieval/page.tsx](../frontend/app/report/%5BsessionId%5D/retrieval/page.tsx) | 7 | TS 依赖与接口 |
| [frontend/app/report/[sessionId]/trace/ClientPage.tsx](../frontend/app/report/%5BsessionId%5D/trace/ClientPage.tsx) | 35 | TS 依赖与接口 |
| [frontend/app/report/[sessionId]/trace/page.tsx](../frontend/app/report/%5BsessionId%5D/trace/page.tsx) | 9 | TS 依赖与接口 |
| [frontend/app/resume/review/page.tsx](../frontend/app/resume/review/page.tsx) | 146 | TS 依赖与接口 |
| [frontend/app/resume/upload/page.tsx](../frontend/app/resume/upload/page.tsx) | 423 | TS 依赖与接口 |
| [frontend/app/settings/page.tsx](../frontend/app/settings/page.tsx) | 521 | TS 依赖与接口 |
| [frontend/app/usage/page.tsx](../frontend/app/usage/page.tsx) | 162 | TS 依赖与接口 |
| [frontend/components/AppShell.tsx](../frontend/components/AppShell.tsx) | 367 | TS 依赖与接口 |
| [frontend/components/AuthModal.tsx](../frontend/components/AuthModal.tsx) | 223 | TS 依赖与接口 |
| [frontend/components/CodeEditor.tsx](../frontend/components/CodeEditor.tsx) | 610 | TS 依赖与接口 |
| [frontend/components/CoderAgentFloat.module.css](../frontend/components/CoderAgentFloat.module.css) | 467 | 文本清单 |
| [frontend/components/CoderAgentFloat.tsx](../frontend/components/CoderAgentFloat.tsx) | 258 | TS 依赖与接口 |
| [frontend/components/CustomSettingsModal.tsx](../frontend/components/CustomSettingsModal.tsx) | 229 | TS 依赖与接口 |
| [frontend/components/DefaultResumeModal.tsx](../frontend/components/DefaultResumeModal.tsx) | 133 | TS 依赖与接口 |
| [frontend/components/DemoNoticeModal.module.css](../frontend/components/DemoNoticeModal.module.css) | 364 | 文本清单 |
| [frontend/components/DemoNoticeModal.tsx](../frontend/components/DemoNoticeModal.tsx) | 233 | TS 依赖与接口 |
| [frontend/components/FeedbackModal.tsx](../frontend/components/FeedbackModal.tsx) | 207 | TS 依赖与接口 |
| [frontend/components/FeedbackProvider.tsx](../frontend/components/FeedbackProvider.tsx) | 34 | TS 依赖与接口 |
| [frontend/components/GrowthLineChart.tsx](../frontend/components/GrowthLineChart.tsx) | 162 | TS 依赖与接口 |
| [frontend/components/MarkdownRenderer.tsx](../frontend/components/MarkdownRenderer.tsx) | 48 | TS 依赖与接口 |
| [frontend/components/OnboardingModal.tsx](../frontend/components/OnboardingModal.tsx) | 96 | TS 依赖与接口 |
| [frontend/components/RadarChart.tsx](../frontend/components/RadarChart.tsx) | 130 | TS 依赖与接口 |
| [frontend/components/ResumeAnalysisModal.tsx](../frontend/components/ResumeAnalysisModal.tsx) | 187 | TS 依赖与接口 |
| [frontend/components/ResumePreviewModal.tsx](../frontend/components/ResumePreviewModal.tsx) | 309 | TS 依赖与接口 |
| [frontend/components/ResumeReviewBoard.tsx](../frontend/components/ResumeReviewBoard.tsx) | 860 | TS 依赖与接口 |
| [frontend/components/SectionTabs.tsx](../frontend/components/SectionTabs.tsx) | 31 | TS 依赖与接口 |
| [frontend/components/Toast.tsx](../frontend/components/Toast.tsx) | 86 | TS 依赖与接口 |
| [frontend/components/Workspace.module.css](../frontend/components/Workspace.module.css) | 152 | 文本清单 |
| [frontend/components/admin/AdminUI.tsx](../frontend/components/admin/AdminUI.tsx) | 40 | TS 依赖与接口 |
| [frontend/components/admin/AnalyticsDashboard.tsx](../frontend/components/admin/AnalyticsDashboard.tsx) | 235 | TS 依赖与接口 |
| [frontend/components/admin/TraceTimeline.tsx](../frontend/components/admin/TraceTimeline.tsx) | 110 | TS 依赖与接口 |
| [frontend/components/interview/AnswerComposer.tsx](../frontend/components/interview/AnswerComposer.tsx) | 184 | TS 依赖与接口 |
| [frontend/components/interview/DisconnectOverlay.tsx](../frontend/components/interview/DisconnectOverlay.tsx) | 32 | TS 依赖与接口 |
| [frontend/components/interview/InterviewAudioPlayer.tsx](../frontend/components/interview/InterviewAudioPlayer.tsx) | 112 | TS 依赖与接口 |
| [frontend/components/interview/InterviewFinalizingPanel.tsx](../frontend/components/interview/InterviewFinalizingPanel.tsx) | 48 | TS 依赖与接口 |
| [frontend/components/interview/InterviewStagePanel.tsx](../frontend/components/interview/InterviewStagePanel.tsx) | 146 | TS 依赖与接口 |
| [frontend/components/interview/InterviewWorkspace.module.css](../frontend/components/interview/InterviewWorkspace.module.css) | 291 | 文本清单 |
| [frontend/components/interview/MessageTimeline.tsx](../frontend/components/interview/MessageTimeline.tsx) | 105 | TS 依赖与接口 |
| [frontend/components/ui.tsx](../frontend/components/ui.tsx) | 366 | TS 依赖与接口 |
| [frontend/hooks/useInterviewWebSocket.ts](../frontend/hooks/useInterviewWebSocket.ts) | 204 | TS 依赖与接口 |
| [frontend/hooks/useRecordedTranscription.ts](../frontend/hooks/useRecordedTranscription.ts) | 133 | TS 依赖与接口 |
| [frontend/lib/admin-types.ts](../frontend/lib/admin-types.ts) | 38 | TS 依赖与接口 |
| [frontend/lib/api.ts](../frontend/lib/api.ts) | 96 | TS 依赖与接口 |
| [frontend/lib/auth-storage.ts](../frontend/lib/auth-storage.ts) | 35 | TS 依赖与接口 |
| [frontend/lib/contact.ts](../frontend/lib/contact.ts) | 12 | TS 依赖与接口 |
| [frontend/lib/demo.ts](../frontend/lib/demo.ts) | 611 | TS 依赖与接口 |
| [frontend/lib/drafts.ts](../frontend/lib/drafts.ts) | 28 | TS 依赖与接口 |
| [frontend/lib/extensions.ts](../frontend/lib/extensions.ts) | 43 | TS 依赖与接口 |
| [frontend/lib/interviewError.ts](../frontend/lib/interviewError.ts) | 14 | TS 依赖与接口 |
| [frontend/lib/mic.ts](../frontend/lib/mic.ts) | 17 | TS 依赖与接口 |
| [frontend/lib/notifications.ts](../frontend/lib/notifications.ts) | 69 | TS 依赖与接口 |
| [frontend/lib/speech-draft.ts](../frontend/lib/speech-draft.ts) | 6 | TS 依赖与接口 |
| [frontend/lib/sse.ts](../frontend/lib/sse.ts) | 88 | TS 依赖与接口 |
| [frontend/lib/tts.ts](../frontend/lib/tts.ts) | 34 | TS 依赖与接口 |
| [frontend/lib/voice.ts](../frontend/lib/voice.ts) | 26 | TS 依赖与接口 |
| [frontend/lib/ws.ts](../frontend/lib/ws.ts) | 18 | TS 依赖与接口 |
| [frontend/next.config.ts](../frontend/next.config.ts) | 27 | TS 依赖与接口 |
| [frontend/package-lock.json](../frontend/package-lock.json) | 3356 | 文本清单 |
| [frontend/package.json](../frontend/package.json) | 30 | 文本清单 |
| [frontend/postcss.config.mjs](../frontend/postcss.config.mjs) | 7 | TS 依赖与接口 |
| [frontend/public/panelsage.svg](../frontend/public/panelsage.svg) | 6 | 文本清单 |
| [frontend/public/promo/coding.webp](../frontend/public/promo/coding.webp) | 60044 B | 二进制元数据 |
| [frontend/public/promo/dashboard.webp](../frontend/public/promo/dashboard.webp) | 72198 B | 二进制元数据 |
| [frontend/public/promo/interview-new.webp](../frontend/public/promo/interview-new.webp) | 67112 B | 二进制元数据 |
| [frontend/public/promo/interview.webp](../frontend/public/promo/interview.webp) | 59568 B | 二进制元数据 |
| [frontend/public/promo/minutes.webp](../frontend/public/promo/minutes.webp) | 82398 B | 二进制元数据 |
| [frontend/public/promo/report.webp](../frontend/public/promo/report.webp) | 65042 B | 二进制元数据 |
| [frontend/public/promo/sample-resume.png](../frontend/public/promo/sample-resume.png) | 388068 B | 二进制元数据 |
| [frontend/tsconfig.json](../frontend/tsconfig.json) | 34 | 文本清单 |
