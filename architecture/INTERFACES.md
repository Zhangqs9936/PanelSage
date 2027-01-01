# HTTP / SSE / WebSocket 接口索引

基准提交：`444ef5d6670f60fa3036e60b6596a9928ebdb27a`。由 Python AST 静态提取，不启动应用。

`前端路径匹配` 仅表示同形路径字符串出现；不证明 HTTP 方法、运行时可达性或参数契约一致。动态组合路径需要结合正文和源码阅读。

| 协议／方法 | 路径 | 处理器与代码位置 | 返回声明 | 前端路径匹配 |
|---|---|---|---|---|
| GET | `/api/admin/stats` | [admin_stats:41](../backend/app/api/admin.py#L41) | `dict` | — |
| GET | `/api/admin/analytics` | [admin_analytics:46](../backend/app/api/admin.py#L46) | `dict` | `frontend/components/admin/AnalyticsDashboard.tsx` |
| GET | `/api/admin/users` | [admin_users:52](../backend/app/api/admin.py#L52) | `PageResponse[AdminUserItem]` | `frontend/app/admin/users/page.tsx` |
| GET | `/api/admin/users/{user_id}` | [admin_user_detail:57](../backend/app/api/admin.py#L57) | `dict` | `frontend/app/admin/users/page.tsx` |
| PATCH | `/api/admin/users/{user_id}` | [admin_update_user:62](../backend/app/api/admin.py#L62) | `AdminUserItem` | `frontend/app/admin/users/page.tsx` |
| POST | `/api/admin/users/{user_id}/quota` | [admin_grant_quota:67](../backend/app/api/admin.py#L67) | `dict` | `frontend/app/admin/users/page.tsx` |
| POST | `/api/admin/users/{user_id}/reset-password` | [admin_reset_password:72](../backend/app/api/admin.py#L72) | `dict` | `frontend/app/admin/users/page.tsx` |
| POST | `/api/admin/users/{user_id}/clear-llm-key` | [admin_clear_llm_key:77](../backend/app/api/admin.py#L77) | `dict` | `frontend/app/admin/users/page.tsx` |
| GET | `/api/admin/logs` | [admin_logs:82](../backend/app/api/admin.py#L82) | `PageResponse[AdminLogItem]` | `frontend/app/admin/logs/page.tsx` |
| GET | `/api/admin/usage/platform` | [admin_platform_usage:87](../backend/app/api/admin.py#L87) | `PlatformUsageResponse` | `frontend/app/admin/usage/page.tsx` |
| GET | `/api/admin/sessions` | [admin_sessions:92](../backend/app/api/admin.py#L92) | `PageResponse[AdminSessionItem]` | `frontend/app/admin/sessions/page.tsx` |
| GET | `/api/admin/sessions/{session_id}` | [admin_session_detail:97](../backend/app/api/admin.py#L97) | `dict` | — |
| GET | `/api/admin/sessions/{session_id}/messages` | [admin_session_messages:102](../backend/app/api/admin.py#L102) | `PageResponse[AdminMessageItem]` | — |
| GET | `/api/admin/sessions/{session_id}/trace` | [admin_session_trace:107](../backend/app/api/admin.py#L107) | `dict` | — |
| GET | `/api/admin/tag-mismatches/stats` | [admin_tag_mismatch_stats:112](../backend/app/api/admin.py#L112) | `dict` | `frontend/app/admin/tag-mismatches/page.tsx` |
| GET | `/api/admin/tag-mismatches` | [admin_tag_mismatches:117](../backend/app/api/admin.py#L117) | `dict` | `frontend/app/admin/tag-mismatches/page.tsx` |
| POST | `/api/admin/tag-mismatches/{item_id}/resolve` | [admin_resolve_tag_mismatch:122](../backend/app/api/admin.py#L122) | `dict` | `frontend/app/admin/tag-mismatches/page.tsx` |
| GET | `/api/admin/question-bank/catalog` | [admin_question_bank_catalog:127](../backend/app/api/admin.py#L127) | `dict` | `frontend/app/admin/tag-mismatches/page.tsx` |
| GET | `/api/admin/tag-mismatches/{item_id}/question` | [admin_tag_mismatch_question:132](../backend/app/api/admin.py#L132) | `dict` | `frontend/app/admin/tag-mismatches/page.tsx` |
| POST | `/api/admin/tag-mismatches/{item_id}/apply` | [admin_apply_tag_mismatch:137](../backend/app/api/admin.py#L137) | `dict` | `frontend/app/admin/tag-mismatches/page.tsx` |
| POST | `/api/auth/register` | [register:32](../backend/app/api/auth.py#L32) | `TokenResponse` | `frontend/components/AuthModal.tsx`<br>`frontend/lib/demo.ts` |
| POST | `/api/auth/login` | [login:51](../backend/app/api/auth.py#L51) | `TokenResponse` | `frontend/components/AuthModal.tsx`<br>`frontend/lib/demo.ts` |
| GET | `/api/auth/me` | [me:63](../backend/app/api/auth.py#L63) | `UserOut` | `frontend/app/admin/layout.tsx`<br>`frontend/app/dashboard/page.tsx`<br>`frontend/app/feishu/page.tsx`<br>`frontend/app/interview/new/page.tsx`<br>`frontend/app/page.tsx`<br>`frontend/app/report/[sessionId]/trace/ClientPage.tsx`<br>`frontend/app/settings/page.tsx`<br>`frontend/components/AppShell.tsx`<br>`frontend/lib/demo.ts` |
| GET | `/api/auth/feishu/config` | [feishu_config:68](../backend/app/api/auth.py#L68) | `dict` | `frontend/app/dashboard/page.tsx`<br>`frontend/app/feishu/page.tsx`<br>`frontend/app/page.tsx`<br>`frontend/app/settings/page.tsx`<br>`frontend/lib/demo.ts` |
| GET | `/api/auth/feishu/start` | [feishu_start:73](../backend/app/api/auth.py#L73) | `dict` | `frontend/app/dashboard/page.tsx`<br>`frontend/app/feishu/page.tsx`<br>`frontend/app/page.tsx`<br>`frontend/app/settings/page.tsx` |
| GET | `/api/auth/feishu/callback` | [feishu_callback:89](../backend/app/api/auth.py#L89) | `RedirectResponse` | — |
| POST | `/api/auth/feishu/unbind` | [feishu_unbind:128](../backend/app/api/auth.py#L128) | `UserOut` | `frontend/app/feishu/page.tsx`<br>`frontend/app/settings/page.tsx` |
| POST | `/api/interview/session/{session_id}/code/run` | [run_code_examples:57](../backend/app/api/code.py#L57) | `CodeRunResponse` | `frontend/components/CodeEditor.tsx` |
| POST | `/api/interview/session/{session_id}/code/submit` | [submit_code:84](../backend/app/api/code.py#L84) | `CodeSubmitResponse` | `frontend/components/CodeEditor.tsx` |
| GET | `/api/daily/question` | [daily_question:13](../backend/app/api/daily.py#L13) | `dict` | `frontend/app/dashboard/page.tsx`<br>`frontend/lib/demo.ts` |
| POST | `/api/feedback` | [submit_feedback:27](../backend/app/api/feedback.py#L27) | `FeedbackOut` | `frontend/components/FeedbackModal.tsx` |
| GET | `/api/feedback/finished-count` | [finished_session_count:62](../backend/app/api/feedback.py#L62) | `dict` | `frontend/app/report/[sessionId]/ClientPage.tsx`<br>`frontend/lib/demo.ts` |
| POST | `/api/feishu/event` | [feishu_event:18](../backend/app/api/feishu.py#L18) | `未声明模型` | — |
| GET | `/api/interview/session/{session_id}` | [get_session:561](../backend/app/api/interview.py#L561) | `dict` | `frontend/app/interview/[sessionId]/ClientPage.tsx`<br>`frontend/components/CodeEditor.tsx` |
| POST | `/api/interview/session/{session_id}/abandon` | [abandon_session:572](../backend/app/api/interview.py#L572) | `dict` | `frontend/app/interview/[sessionId]/ClientPage.tsx` |
| GET | `/api/interview/session/{session_id}/report` | [get_report:603](../backend/app/api/interview.py#L603) | `dict` | `frontend/app/report/[sessionId]/ClientPage.tsx` |
| GET | `/api/interview/session/{session_id}/report/export` | [export_report:627](../backend/app/api/interview.py#L627) | `Response` | `frontend/app/report/[sessionId]/ClientPage.tsx` |
| POST | `/api/interview/session` | [create_session:849](../backend/app/api/interview.py#L849) | `SessionOut` | `frontend/app/interview/new/page.tsx`<br>`frontend/lib/demo.ts` |
| GET | `/api/interview/session/{session_id}/create-progress` | [get_create_progress:949](../backend/app/api/interview.py#L949) | `CreateProgressOut` | `frontend/app/interview/new/page.tsx` |
| POST | `/api/interview/session/{session_id}/answer` | [submit_answer:1081](../backend/app/api/interview.py#L1081) | `AnswerOut` | — |
| POST | `/api/interview/session/{session_id}/answer/stream` | [submit_answer_stream:1112](../backend/app/api/interview.py#L1112) | `StreamingResponse` | `frontend/app/interview/[sessionId]/ClientPage.tsx` |
| GET | `/api/interview/history` | [get_history:1172](../backend/app/api/interview.py#L1172) | `dict` | `frontend/app/dashboard/page.tsx`<br>`frontend/app/history/page.tsx`<br>`frontend/lib/demo.ts` |
| GET | `/api/interview/growth` | [get_growth:1254](../backend/app/api/interview.py#L1254) | `dict` | `frontend/app/dashboard/page.tsx`<br>`frontend/app/growth/page.tsx`<br>`frontend/lib/demo.ts` |
| POST | `/api/interview/growth/insight` | [growth_insight:1333](../backend/app/api/interview.py#L1333) | `dict` | `frontend/app/growth/page.tsx` |
| WEBSOCKET | `/ws/interview/{session_id}` | [interview_websocket:102](../backend/app/api/interview_ws.py#L102) | `None` | `frontend/lib/ws.ts` |
| GET | `/api/meta/job-catalog` | [job_catalog:22](../backend/app/api/meta.py#L22) | `dict` | `frontend/app/interview/new/page.tsx`<br>`frontend/lib/demo.ts` |
| GET | `/api/meta/infer-role` | [infer_role_from_resume:46](../backend/app/api/meta.py#L46) | `dict` | `frontend/app/interview/new/page.tsx`<br>`frontend/lib/demo.ts` |
| GET | `/api/minutes/config` | [get_minutes_config:157](../backend/app/api/minutes.py#L157) | `dict[str, Any]` | `frontend/app/minutes/page.tsx`<br>`frontend/app/settings/page.tsx`<br>`frontend/lib/demo.ts` |
| PUT | `/api/minutes/config` | [put_minutes_config:167](../backend/app/api/minutes.py#L167) | `dict[str, Any]` | `frontend/app/minutes/page.tsx`<br>`frontend/app/settings/page.tsx`<br>`frontend/lib/demo.ts` |
| POST | `/api/minutes/mcp/oauth/start` | [oauth_start:210](../backend/app/api/minutes.py#L210) | `dict[str, Any]` | `frontend/app/minutes/page.tsx`<br>`frontend/app/settings/page.tsx` |
| GET | `/api/minutes/mcp/oauth/callback` | [oauth_callback:229](../backend/app/api/minutes.py#L229) | `RedirectResponse` | — |
| POST | `/api/minutes/mcp/test` | [test_mcp_connection:251](../backend/app/api/minutes.py#L251) | `dict[str, Any]` | `frontend/app/minutes/page.tsx` |
| POST | `/api/minutes/mcp/call` | [call_mcp_tool:288](../backend/app/api/minutes.py#L288) | `dict[str, Any]` | `frontend/app/minutes/page.tsx` |
| GET | `/api/minutes/recordings` | [list_recordings:322](../backend/app/api/minutes.py#L322) | `list[dict[str, Any]]` | `frontend/app/minutes/page.tsx`<br>`frontend/lib/demo.ts` |
| GET | `/api/minutes/recordings/{recording_id}` | [get_recording:336](../backend/app/api/minutes.py#L336) | `dict[str, Any]` | `frontend/app/minutes/page.tsx` |
| GET | `/api/minutes/recordings/{recording_id}/audio` | [stream_recording_audio:346](../backend/app/api/minutes.py#L346) | `未声明模型` | `frontend/app/minutes/[recordingId]/replay/ClientPage.tsx`<br>`frontend/app/minutes/page.tsx` |
| POST | `/api/minutes/recordings/upload` | [upload_recording:361](../backend/app/api/minutes.py#L361) | `dict[str, Any]` | `frontend/app/minutes/page.tsx` |
| POST | `/api/minutes/recordings/from-text` | [create_recording_from_text:414](../backend/app/api/minutes.py#L414) | `dict[str, Any]` | `frontend/app/minutes/page.tsx` |
| PUT | `/api/minutes/recordings/{recording_id}` | [update_recording:442](../backend/app/api/minutes.py#L442) | `dict[str, Any]` | `frontend/app/minutes/page.tsx` |
| POST | `/api/minutes/recordings/{recording_id}/transcribe` | [transcribe_recording:468](../backend/app/api/minutes.py#L468) | `dict[str, Any]` | `frontend/app/minutes/page.tsx` |
| POST | `/api/minutes/recordings/{recording_id}/analyze` | [analyze_recording:509](../backend/app/api/minutes.py#L509) | `dict[str, Any]` | `frontend/app/minutes/page.tsx` |
| DELETE | `/api/minutes/recordings/{recording_id}` | [delete_recording:548](../backend/app/api/minutes.py#L548) | `dict[str, Any]` | `frontend/app/minutes/page.tsx` |
| GET | `/api/observability/metrics` | [observability_metrics:17](../backend/app/api/observability.py#L17) | `dict` | `frontend/app/admin/observability/page.tsx` |
| GET | `/api/observability/sessions/{session_id}/trace` | [session_trace:22](../backend/app/api/observability.py#L22) | `dict` | `frontend/app/admin/observability/page.tsx`<br>`frontend/app/admin/observability/sessions/[sessionId]/ClientPage.tsx` |
| GET | `/api/minutes/recordings/{recording_id}/replay` | [get_replay:79](../backend/app/api/recording_replay.py#L79) | `未声明模型` | `frontend/app/minutes/[recordingId]/replay/ClientPage.tsx` |
| POST | `/api/minutes/recordings/{recording_id}/replay/transcribe` | [timed_transcribe:85](../backend/app/api/recording_replay.py#L85) | `未声明模型` | — |
| POST | `/api/minutes/recordings/{recording_id}/replay/align` | [align:115](../backend/app/api/recording_replay.py#L115) | `未声明模型` | — |
| PUT | `/api/minutes/recordings/{recording_id}/replay/links/{qa_index}` | [set_link:159](../backend/app/api/recording_replay.py#L159) | `未声明模型` | — |
| DELETE | `/api/minutes/recordings/{recording_id}/replay/links/{qa_index}` | [reset_link:181](../backend/app/api/recording_replay.py#L181) | `未声明模型` | — |
| GET | `/api/resume` | [list_resumes:73](../backend/app/api/resume.py#L73) | `list[ResumeOut]` | `frontend/app/dashboard/page.tsx`<br>`frontend/app/interview/new/page.tsx`<br>`frontend/app/resume/review/page.tsx`<br>`frontend/app/resume/upload/page.tsx`<br>`frontend/lib/demo.ts` |
| GET | `/api/resume/sample` | [sample_resume_info:86](../backend/app/api/resume.py#L86) | `SampleResumeInfo` | `frontend/components/DefaultResumeModal.tsx`<br>`frontend/lib/demo.ts` |
| GET | `/api/resume/sample/preview` | [sample_resume_preview:99](../backend/app/api/resume.py#L99) | `未声明模型` | — |
| POST | `/api/resume/sample/use` | [use_sample_resume:107](../backend/app/api/resume.py#L107) | `ResumeOut` | `frontend/app/interview/new/page.tsx`<br>`frontend/lib/demo.ts` |
| GET | `/api/resume/{resume_id}` | [get_resume:114](../backend/app/api/resume.py#L114) | `ResumeOut` | `frontend/app/resume/upload/page.tsx` |
| POST | `/api/resume/upload` | [upload_resume:123](../backend/app/api/resume.py#L123) | `ResumeOut` | `frontend/app/resume/upload/page.tsx` |
| POST | `/api/resume/{resume_id}/parse` | [parse_resume:168](../backend/app/api/resume.py#L168) | `ParseResult` | `frontend/app/resume/upload/page.tsx` |
| PUT | `/api/resume/{resume_id}/profile` | [update_profile:188](../backend/app/api/resume.py#L188) | `ResumeOut` | `frontend/app/resume/upload/page.tsx` |
| DELETE | `/api/resume/{resume_id}` | [delete_resume:202](../backend/app/api/resume.py#L202) | `None` | `frontend/app/resume/upload/page.tsx` |
| GET | `/api/resume/{resume_id}/file` | [download_resume_file:230](../backend/app/api/resume.py#L230) | `未声明模型` | — |
| GET | `/api/resume/{resume_id}/pages` | [resume_page_count:257](../backend/app/api/resume.py#L257) | `未声明模型` | `frontend/components/ResumePreviewModal.tsx` |
| GET | `/api/resume/{resume_id}/page/{page_no}` | [resume_page_image:281](../backend/app/api/resume.py#L281) | `未声明模型` | `frontend/components/ResumePreviewModal.tsx` |
| GET | `/api/resume/{resume_id}/text-preview` | [resume_text_preview:317](../backend/app/api/resume.py#L317) | `dict` | `frontend/components/ResumePreviewModal.tsx` |
| POST | `/api/resume/{resume_id}/analyze` | [analyze_resume_api:333](../backend/app/api/resume.py#L333) | `dict` | `frontend/app/resume/upload/page.tsx` |
| GET | `/api/resume/{resume_id}/analyze/export` | [export_resume_analysis:356](../backend/app/api/resume.py#L356) | `未声明模型` | `frontend/components/ResumeAnalysisModal.tsx` |
| GET | `/api/resume/{resume_id}/review` | [get_resume_review:465](../backend/app/api/resume.py#L465) | `ResumeReviewOut` | `frontend/app/resume/review/page.tsx` |
| POST | `/api/resume/{resume_id}/review/items` | [create_review_item:476](../backend/app/api/resume.py#L476) | `ResumeReviewOut` | `frontend/components/ResumeReviewBoard.tsx` |
| PATCH | `/api/resume/{resume_id}/review/items/{item_key}` | [update_review_item:502](../backend/app/api/resume.py#L502) | `ResumeReviewOut` | `frontend/components/ResumeReviewBoard.tsx` |
| DELETE | `/api/resume/{resume_id}/review/items/{item_key}` | [remove_review_item:523](../backend/app/api/resume.py#L523) | `ResumeReviewOut` | `frontend/components/ResumeReviewBoard.tsx` |
| POST | `/api/resume/{resume_id}/review/items/{item_key}/bullets` | [create_review_bullet:541](../backend/app/api/resume.py#L541) | `ResumeReviewOut` | `frontend/components/ResumeReviewBoard.tsx` |
| PATCH | `/api/resume/{resume_id}/review/items/{item_key}/bullets/{bullet_key}` | [edit_review_bullet:565](../backend/app/api/resume.py#L565) | `ResumeReviewOut` | `frontend/components/ResumeReviewBoard.tsx` |
| DELETE | `/api/resume/{resume_id}/review/items/{item_key}/bullets/{bullet_key}` | [remove_review_bullet:590](../backend/app/api/resume.py#L590) | `ResumeReviewOut` | `frontend/components/ResumeReviewBoard.tsx` |
| POST | `/api/resume/{resume_id}/review/notes` | [create_resume_review_note:615](../backend/app/api/resume.py#L615) | `BulletNoteOut` | `frontend/components/ResumeReviewBoard.tsx` |
| PUT | `/api/resume/{resume_id}/review/notes/{note_id}` | [update_resume_review_note:655](../backend/app/api/resume.py#L655) | `BulletNoteOut` | `frontend/components/ResumeReviewBoard.tsx` |
| DELETE | `/api/resume/{resume_id}/review/notes/{note_id}` | [delete_resume_review_note:680](../backend/app/api/resume.py#L680) | `None` | `frontend/components/ResumeReviewBoard.tsx` |
| GET | `/api/interview/session/{session_id}/retrieval` | [retrieval:13](../backend/app/api/retrieval_provenance.py#L13) | `未声明模型` | `frontend/app/report/[sessionId]/retrieval/ClientPage.tsx` |
| GET | `/api/settings/llm` | [get_llm_setting:80](../backend/app/api/settings.py#L80) | `LlmSettingOut` | `frontend/app/settings/page.tsx`<br>`frontend/lib/demo.ts` |
| PUT | `/api/settings/llm` | [put_llm_setting:103](../backend/app/api/settings.py#L103) | `LlmSettingOut` | `frontend/app/settings/page.tsx`<br>`frontend/lib/demo.ts` |
| GET | `/api/settings/usage` | [get_usage:161](../backend/app/api/settings.py#L161) | `dict` | `frontend/app/usage/page.tsx` |
| GET | `/api/settings/usage/session/{session_id}` | [get_session_usage:169](../backend/app/api/settings.py#L169) | `dict` | — |
| GET | `/api/voice/status` | [voice_status:33](../backend/app/api/voice.py#L33) | `dict` | `frontend/lib/demo.ts`<br>`frontend/lib/voice.ts` |
| POST | `/api/voice/transcribe` | [transcribe_audio:38](../backend/app/api/voice.py#L38) | `dict` | `frontend/hooks/useRecordedTranscription.ts` |
| GET | `/api/voice/tts` | [text_to_speech:72](../backend/app/api/voice.py#L72) | `StreamingResponse` | `frontend/lib/tts.ts` |
| GET | `/api/health` | [health:163](../backend/app/main.py#L163) | `dict` | `frontend/components/admin/AnalyticsDashboard.tsx` |
| GET | `/api/ready` | [readiness:168](../backend/app/main.py#L168) | `dict` | `frontend/components/admin/AnalyticsDashboard.tsx` |

## 请求契约与直接调用

仅展示装饰器和处理器的静态契约；被调用函数内部依赖见 `source-index.json`。

### GET /api/admin/stats

```python
admin_stats(service: Service)
```

直接内部调用：由方法调用或局部逻辑处理。

### GET /api/admin/analytics

```python
admin_analytics(response: Response, query: Annotated[AnalyticsQuery, Query()], db: Session=Depends(get_db))
```

直接内部调用：`app.services.admin_analytics_service.AdminAnalyticsService`。

### GET /api/admin/users

```python
admin_users(query: Annotated[UserQuery, Query()], service: Service)
```

直接内部调用：由方法调用或局部逻辑处理。

### GET /api/admin/users/{user_id}

```python
admin_user_detail(user_id: ResourceId, service: Service)
```

直接内部调用：由方法调用或局部逻辑处理。

### PATCH /api/admin/users/{user_id}

```python
admin_update_user(user_id: ResourceId, body: UserUpdateBody, admin: Admin, service: Service)
```

直接内部调用：由方法调用或局部逻辑处理。

### POST /api/admin/users/{user_id}/quota

```python
admin_grant_quota(user_id: ResourceId, body: QuotaGrantBody, admin: Admin, service: Service)
```

直接内部调用：由方法调用或局部逻辑处理。

### POST /api/admin/users/{user_id}/reset-password

```python
admin_reset_password(user_id: ResourceId, body: ResetPasswordBody, admin: Admin, service: Service)
```

直接内部调用：由方法调用或局部逻辑处理。

### POST /api/admin/users/{user_id}/clear-llm-key

```python
admin_clear_llm_key(user_id: ResourceId, admin: Admin, service: Service)
```

直接内部调用：由方法调用或局部逻辑处理。

### GET /api/admin/logs

```python
admin_logs(query: Annotated[LogQuery, Query()], service: Service)
```

直接内部调用：由方法调用或局部逻辑处理。

### GET /api/admin/usage/platform

```python
admin_platform_usage(query: Annotated[UsageQuery, Query()], service: Service)
```

直接内部调用：由方法调用或局部逻辑处理。

### GET /api/admin/sessions

```python
admin_sessions(query: Annotated[SessionQuery, Query()], service: Service)
```

直接内部调用：由方法调用或局部逻辑处理。

### GET /api/admin/sessions/{session_id}

```python
admin_session_detail(session_id: ResourceId, service: Service)
```

直接内部调用：由方法调用或局部逻辑处理。

### GET /api/admin/sessions/{session_id}/messages

```python
admin_session_messages(session_id: ResourceId, query: Annotated[MessageQuery, Query()], service: Service)
```

直接内部调用：由方法调用或局部逻辑处理。

### GET /api/admin/sessions/{session_id}/trace

```python
admin_session_trace(session_id: ResourceId, db: Session=Depends(get_db))
```

直接内部调用：`app.services.admin_trace_service.AdminTraceService`。

### GET /api/admin/tag-mismatches/stats

```python
admin_tag_mismatch_stats(service: Reviews)
```

直接内部调用：由方法调用或局部逻辑处理。

### GET /api/admin/tag-mismatches

```python
admin_tag_mismatches(query: Annotated[ReviewQuery, Query()], service: Reviews)
```

直接内部调用：由方法调用或局部逻辑处理。

### POST /api/admin/tag-mismatches/{item_id}/resolve

```python
admin_resolve_tag_mismatch(item_id: ResourceId, body: TagMismatchResolveBody, admin: Admin, service: Reviews)
```

直接内部调用：由方法调用或局部逻辑处理。

### GET /api/admin/question-bank/catalog

```python
admin_question_bank_catalog()
```

直接内部调用：`app.services.admin_review_service.AdminReviewService.catalog`。

### GET /api/admin/tag-mismatches/{item_id}/question

```python
admin_tag_mismatch_question(item_id: ResourceId, service: Reviews)
```

直接内部调用：由方法调用或局部逻辑处理。

### POST /api/admin/tag-mismatches/{item_id}/apply

```python
admin_apply_tag_mismatch(item_id: ResourceId, body: TagMismatchApplyBody, admin: Admin, service: Reviews)
```

直接内部调用：由方法调用或局部逻辑处理。

### POST /api/auth/register

```python
register(payload: RegisterRequest, db: Session=Depends(get_db))
```

直接内部调用：`app.models.User`, `app.schemas.auth.TokenResponse`, `app.services.auth_service.create_token`, `app.services.auth_service.hash_password`, `app.services.billing.admin_username_set`, `app.services.billing.touch_active`。

### POST /api/auth/login

```python
login(payload: LoginRequest, db: Session=Depends(get_db))
```

直接内部调用：`app.schemas.auth.TokenResponse`, `app.services.auth_service.create_token`, `app.services.auth_service.verify_password`, `app.services.billing.touch_active`。

### GET /api/auth/me

```python
me(current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：由方法调用或局部逻辑处理。

### GET /api/auth/feishu/config

```python
feishu_config()
```

直接内部调用：`app.services.feishu_oauth.oauth_enabled`。

### GET /api/auth/feishu/start

```python
feishu_start(mode: str=Query(default='bind'), current_user: User | None=Depends(get_optional_user))
```

直接内部调用：`app.services.feishu_oauth.authorize_url`。

### GET /api/auth/feishu/callback

```python
feishu_callback(code: str='', state: str='', db: Session=Depends(get_db))
```

直接内部调用：`app.services.feishu_oauth.apply_feishu_identity`, `app.services.feishu_oauth.decode_oauth_state`, `app.services.feishu_oauth.exchange_code`, `app.services.feishu_oauth.fetch_userinfo`, `app.services.feishu_oauth.web_origin`。

### POST /api/auth/feishu/unbind

```python
feishu_unbind(current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：由方法调用或局部逻辑处理。

### POST /api/interview/session/{session_id}/code/run

```python
run_code_examples(session_id: int, payload: CodeRunRequest, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.api.interview._get_owned_session`, `app.schemas.api.CodeRunResponse`, `app.services.code_judger.get_problem`, `app.services.code_judger.run_examples`, `app.services.question_bank.build_problem_view`。

### POST /api/interview/session/{session_id}/code/submit

```python
submit_code(session_id: int, payload: CodeSubmitRequest, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.schemas.api.CodeSubmitResponse`, `app.services.interview_operations.run_operation`。

### GET /api/daily/question

```python
daily_question(current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.services.daily_question.get_daily_question`。

### POST /api/feedback

```python
submit_feedback(payload: FeedbackCreate, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.models.UserFeedback`, `app.schemas.feedback.FeedbackOut`, `app.services.feishu_notify.send_feishu_text`。

### GET /api/feedback/finished-count

```python
finished_session_count(current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：由方法调用或局部逻辑处理。

### POST /api/feishu/event

```python
feishu_event(request: Request)
```

直接内部调用：`app.services.feishu_dispatch.process_inbound_async`, `app.services.feishu_events.flatten_message_event`, `app.services.feishu_events.parse_callback`。

### GET /api/interview/session/{session_id}

```python
get_session(session_id: int, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：由方法调用或局部逻辑处理。

### POST /api/interview/session/{session_id}/abandon

```python
abandon_session(session_id: int, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.services.interview_operations.run_operation`。

### GET /api/interview/session/{session_id}/report

```python
get_report(session_id: int, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：由方法调用或局部逻辑处理。

### GET /api/interview/session/{session_id}/report/export

```python
export_report(session_id: int, format: str='docx', current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.services.report_export.build_report_docx`, `app.services.report_pdf.build_report_pdf`。

### POST /api/interview/session

```python
create_session(payload: CreateSessionRequest, background_tasks: BackgroundTasks, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.models.InterviewSession`, `app.schemas.api.SessionOut`, `app.services.billing.assert_platform_allowed`, `app.services.billing.reserve_session_quota`, `app.services.billing.uses_platform_key`, `app.services.create_timing_log.begin`。

### GET /api/interview/session/{session_id}/create-progress

```python
get_create_progress(session_id: int, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.schemas.api.CreateProgressOut`, `app.services.creation_recovery.fail_creation`。

### POST /api/interview/session/{session_id}/answer

```python
submit_answer(session_id: int, payload: AnswerRequest, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.schemas.api.AnswerOut`。

### POST /api/interview/session/{session_id}/answer/stream

```python
submit_answer_stream(session_id: int, payload: AnswerRequest, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.db.SessionLocal`, `app.observability.trace_context.new_trace_id`, `app.observability.trace_context.set_session_id`, `app.observability.trace_context.set_trace_id`, `app.services.client_errors.public_error_message`。

### GET /api/interview/history

```python
get_history(q: str='', status: str='', target_role: str='', target_company: str='', page: int=1, page_size: int=20, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.models.InterviewSession.started_at.desc`, `app.models.InterviewSession.target_company.contains`, `app.models.InterviewSession.target_role.contains`, `app.models.ScoreReport.session_id.in_`。

### GET /api/interview/growth

```python
get_growth(current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.models.InterviewSession.started_at.asc`, `app.models.ScoreReport.session_id.in_`, `app.services.growth.build_growth_timeline`。

### POST /api/interview/growth/insight

```python
growth_insight(current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.services.billing.assert_platform_allowed`, `app.services.growth.build_growth_insight`。

### WEBSOCKET /ws/interview/{session_id}

```python
interview_websocket(websocket: WebSocket, session_id: int, token: str=Query(default=''))
```

直接内部调用：`app.schemas.api.AnswerRequest.model_validate`, `app.services.client_errors.public_error_message`。

### GET /api/meta/job-catalog

```python
job_catalog(current_user: User=Depends(get_current_user))
```

直接内部调用：`app.services.job_roles.all_categories`, `app.services.job_roles.all_roles`, `app.services.job_roles.load_companies`。

### GET /api/meta/infer-role

```python
infer_role_from_resume(resume_id: int, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.services.job_roles.infer_roles`, `app.services.job_roles.role_name`。

### GET /api/minutes/config

```python
get_minutes_config(current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.services.mcp_minutes.get_or_create_minutes_setting`。

### PUT /api/minutes/config

```python
put_minutes_config(payload: MinutesConfigIn, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.services.llm.manager.encrypt_key`, `app.services.mcp_minutes.get_or_create_minutes_setting`, `app.services.mcp_minutes.normalize_mcp_url`。

### POST /api/minutes/mcp/oauth/start

```python
oauth_start(request: Request, payload: OAuthStartIn | None=None, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.services.mcp_minutes.get_or_create_minutes_setting`, `app.services.mcp_minutes.start_mcp_oauth`。

### GET /api/minutes/mcp/oauth/callback

```python
oauth_callback(code: str=Query(default=''), state: str=Query(default=''), error: str=Query(default=''), error_description: str=Query(default=''), db: Session=Depends(get_db))
```

直接内部调用：`app.services.mcp_minutes.complete_mcp_oauth`。

### POST /api/minutes/mcp/test

```python
test_mcp_connection(current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.services.llm.manager.decrypt_key`, `app.services.mcp_minutes.get_or_create_minutes_setting`, `app.services.mcp_minutes.mcp_initialize_and_list_tools`。

### POST /api/minutes/mcp/call

```python
call_mcp_tool(payload: McpCallIn, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.services.mcp_minutes.mcp_call_tool`。

### GET /api/minutes/recordings

```python
list_recordings(current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：由方法调用或局部逻辑处理。

### GET /api/minutes/recordings/{recording_id}

```python
get_recording(recording_id: int, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：由方法调用或局部逻辑处理。

### GET /api/minutes/recordings/{recording_id}/audio

```python
stream_recording_audio(recording_id: int, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：由方法调用或局部逻辑处理。

### POST /api/minutes/recordings/upload

```python
upload_recording(file: UploadFile=File(...), title: str=Form(default=''), company: str=Form(default=''), target_role: str=Form(default=''), interview_round: str=Form(default=''), source: str=Form(default='audio_upload'), duration_seconds: int=Form(default=0), current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.models.InterviewRecording`。

### POST /api/minutes/recordings/from-text

```python
create_recording_from_text(payload: RecordingFromTextIn, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.models.InterviewRecording`。

### PUT /api/minutes/recordings/{recording_id}

```python
update_recording(recording_id: int, payload: RecordingUpdateIn, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：由方法调用或局部逻辑处理。

### POST /api/minutes/recordings/{recording_id}/transcribe

```python
transcribe_recording(recording_id: int, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.services.stt.transcribe`。

### POST /api/minutes/recordings/{recording_id}/analyze

```python
analyze_recording(recording_id: int, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.services.mcp_minutes.analyze_interview_transcript`。

### DELETE /api/minutes/recordings/{recording_id}

```python
delete_recording(recording_id: int, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：由方法调用或局部逻辑处理。

### GET /api/observability/metrics

```python
observability_metrics()
```

直接内部调用：`app.observability.metrics.metrics_registry.snapshot`。

### GET /api/observability/sessions/{session_id}/trace

```python
session_trace(session_id: Annotated[int, Path(gt=0, le=MAX_DATABASE_ID)], db: Session=Depends(get_db))
```

直接内部调用：`app.services.admin_trace_service.AdminTraceService`。

### GET /api/minutes/recordings/{recording_id}/replay

```python
get_replay(recording_id: int, user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.api.minutes._user_recording_or_404`。

### POST /api/minutes/recordings/{recording_id}/replay/transcribe

```python
timed_transcribe(recording_id: int, payload: VersionIn, user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.api.minutes._recording_path`, `app.api.minutes._user_recording_or_404`, `app.models.recording_replay.RecordingReplay`, `app.services.recording_replay.fingerprint`, `app.services.recording_replay.validate_segments`, `app.services.timed_transcription.transcribe_segments`。

### POST /api/minutes/recordings/{recording_id}/replay/align

```python
align(recording_id: int, payload: VersionIn, user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.api.minutes._user_recording_or_404`, `app.services.llm.client.UsageSink`, `app.services.mcp_minutes._build_user_llm`, `app.services.recording_replay.align_questions`, `app.services.recording_replay.fingerprint`, `app.services.recording_replay.parse_list`, `app.services.recording_replay.questions`。

### PUT /api/minutes/recordings/{recording_id}/replay/links/{qa_index}

```python
set_link(recording_id: int, qa_index: int, payload: LinkIn, user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.api.minutes._user_recording_or_404`, `app.services.recording_replay.fingerprint`, `app.services.recording_replay.make_link`, `app.services.recording_replay.parse_list`, `app.services.recording_replay.questions`。

### DELETE /api/minutes/recordings/{recording_id}/replay/links/{qa_index}

```python
reset_link(recording_id: int, qa_index: int, expected_version: int, expected_revision: str, user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.api.minutes._user_recording_or_404`, `app.services.recording_replay.parse_list`。

### GET /api/resume

```python
list_resumes(current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.models.Resume.created_at.desc`, `app.models.Resume.deleted_at.is_`, `app.models.Resume.is_sample.asc`。

### GET /api/resume/sample

```python
sample_resume_info(current_user: User=Depends(get_current_user))
```

直接内部调用：`app.schemas.resume.SampleResumeInfo`, `app.services.sample_resume.sample_resume_data`。

### GET /api/resume/sample/preview

```python
sample_resume_preview(current_user: User=Depends(get_current_user))
```

直接内部调用：由方法调用或局部逻辑处理。

### POST /api/resume/sample/use

```python
use_sample_resume(current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.services.sample_resume.ensure_sample_resume`。

### GET /api/resume/{resume_id}

```python
get_resume(resume_id: int, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：由方法调用或局部逻辑处理。

### POST /api/resume/upload

```python
upload_resume(file: UploadFile=File(...), current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.models.Resume`, `app.services.resume_service.extract_text`。

### POST /api/resume/{resume_id}/parse

```python
parse_resume(resume_id: int, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.schemas.resume.ParseResult`, `app.services.billing.assert_platform_allowed`, `app.services.resume_service.build_profile`。

### PUT /api/resume/{resume_id}/profile

```python
update_profile(resume_id: int, payload: ProfileUpdate, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：由方法调用或局部逻辑处理。

### DELETE /api/resume/{resume_id}

```python
delete_resume(resume_id: int, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：由方法调用或局部逻辑处理。

### GET /api/resume/{resume_id}/file

```python
download_resume_file(resume_id: int, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：由方法调用或局部逻辑处理。

### GET /api/resume/{resume_id}/pages

```python
resume_page_count(resume_id: int, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：由方法调用或局部逻辑处理。

### GET /api/resume/{resume_id}/page/{page_no}

```python
resume_page_image(resume_id: int, page_no: int, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：由方法调用或局部逻辑处理。

### GET /api/resume/{resume_id}/text-preview

```python
resume_text_preview(resume_id: int, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：由方法调用或局部逻辑处理。

### POST /api/resume/{resume_id}/analyze

```python
analyze_resume_api(resume_id: int, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.services.billing.assert_platform_allowed`, `app.services.resume_analysis.analyze_resume`。

### GET /api/resume/{resume_id}/analyze/export

```python
export_resume_analysis(resume_id: int, format: str='docx', current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.services.resume_analysis_export.build_analysis_docx`, `app.services.resume_analysis_export.build_analysis_pdf`。

### GET /api/resume/{resume_id}/review

```python
get_resume_review(resume_id: int, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：由方法调用或局部逻辑处理。

### POST /api/resume/{resume_id}/review/items

```python
create_review_item(resume_id: int, payload: ReviewItemCreate, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.services.resume_review.add_review_item`。

### PATCH /api/resume/{resume_id}/review/items/{item_key}

```python
update_review_item(resume_id: int, item_key: str, payload: ReviewItemUpdate, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.services.resume_review.rename_review_item`。

### DELETE /api/resume/{resume_id}/review/items/{item_key}

```python
remove_review_item(resume_id: int, item_key: str, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.services.resume_review.delete_review_item`。

### POST /api/resume/{resume_id}/review/items/{item_key}/bullets

```python
create_review_bullet(resume_id: int, item_key: str, payload: ReviewBulletCreate, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.services.resume_review.add_review_bullet`。

### PATCH /api/resume/{resume_id}/review/items/{item_key}/bullets/{bullet_key}

```python
edit_review_bullet(resume_id: int, item_key: str, bullet_key: str, payload: ReviewBulletUpdate, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.services.resume_review.update_review_bullet`。

### DELETE /api/resume/{resume_id}/review/items/{item_key}/bullets/{bullet_key}

```python
remove_review_bullet(resume_id: int, item_key: str, bullet_key: str, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.services.resume_review.delete_review_bullet`。

### POST /api/resume/{resume_id}/review/notes

```python
create_resume_review_note(resume_id: int, payload: BulletNoteCreate, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.models.ResumeBulletNote`, `app.services.resume_review.validate_note_payload`。

### PUT /api/resume/{resume_id}/review/notes/{note_id}

```python
update_resume_review_note(resume_id: int, note_id: int, payload: BulletNoteUpdate, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.services.resume_review.validate_note_payload`。

### DELETE /api/resume/{resume_id}/review/notes/{note_id}

```python
delete_resume_review_note(resume_id: int, note_id: int, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：由方法调用或局部逻辑处理。

### GET /api/interview/session/{session_id}/retrieval

```python
retrieval(session_id: int, user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.services.retrieval_provenance.build_provenance`, `app.services.retrieval_provenance.object_json`。

### GET /api/settings/llm

```python
get_llm_setting(current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.services.llm.manager.normalize_model_id`。

### PUT /api/settings/llm

```python
put_llm_setting(payload: LlmSettingIn, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.models.UserLlmSetting`, `app.services.llm.manager.encrypt_key`, `app.services.llm.manager.find_model`, `app.services.llm.manager.find_provider`, `app.services.llm.manager.normalize_custom_base_url`, `app.services.llm.manager.normalize_model_id`。

### GET /api/settings/usage

```python
get_usage(current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：`app.services.llm_usage_stats.summarize_user_usage`。

### GET /api/settings/usage/session/{session_id}

```python
get_session_usage(session_id: int, current_user: User=Depends(get_current_user), db: Session=Depends(get_db))
```

直接内部调用：由方法调用或局部逻辑处理。

### GET /api/voice/status

```python
voice_status()
```

直接内部调用：由方法调用或局部逻辑处理。

### POST /api/voice/transcribe

```python
transcribe_audio(file: UploadFile=File(...), prompt: str=Query(default=''), current_user: User=Depends(get_current_user))
```

直接内部调用：`app.services.stt.transcribe`。

### GET /api/voice/tts

```python
text_to_speech(text: str, current_user: User=Depends(get_current_user))
```

直接内部调用：`app.services.tts.synthesize`。

### GET /api/health

```python
health()
```

直接内部调用：由方法调用或局部逻辑处理。

### GET /api/ready

```python
readiness(db: Session=Depends(get_db))
```

直接内部调用：由方法调用或局部逻辑处理。
