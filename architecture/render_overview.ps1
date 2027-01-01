param([string]$OutputDirectory = $PSScriptRoot)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
$width = 2160
$height = 2110
$bitmap = New-Object System.Drawing.Bitmap($width, $height)
$graphics = [System.Drawing.Graphics]::FromImage($bitmap)
$graphics.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
$graphics.TextRenderingHint = [System.Drawing.Text.TextRenderingHint]::AntiAliasGridFit
$graphics.Clear([System.Drawing.ColorTranslator]::FromHtml('#f7f9fc'))
$svg = New-Object System.Text.StringBuilder
[void]$svg.AppendLine('<svg xmlns="http://www.w3.org/2000/svg" width="2160" height="2110" viewBox="0 0 2160 2110" role="img" aria-labelledby="title desc">')
[void]$svg.AppendLine('<title id="title">PanelSage 架构</title><desc id="desc">六层架构、模块职责及接口关系。</desc>')
[void]$svg.AppendLine('<rect width="2160" height="2110" fill="#f7f9fc"/>')
$fonts = @{}
function Paint-Text([string]$value, [float]$x, [float]$y, [int]$size = 22, [string]$color = '#23334b', [bool]$bold = $false) {
    $style = if ($bold) { [System.Drawing.FontStyle]::Bold } else { [System.Drawing.FontStyle]::Regular }
    $key = "$size-$bold"
    if (-not $fonts.ContainsKey($key)) { $fonts[$key] = New-Object System.Drawing.Font('Microsoft YaHei UI', $size, $style, [System.Drawing.GraphicsUnit]::Pixel) }
    $brush = New-Object System.Drawing.SolidBrush([System.Drawing.ColorTranslator]::FromHtml($color))
    $graphics.DrawString($value, $fonts[$key], $brush, $x, $y)
    $brush.Dispose()
    $escaped = [System.Security.SecurityElement]::Escape($value)
    $weight = if ($bold) { 600 } else { 400 }
    [void]$svg.AppendLine("<text x='$x' y='$($y + $size)' font-family='Microsoft YaHei UI, sans-serif' font-size='$size' font-weight='$weight' fill='$color'>$escaped</text>")
}
function Paint-Box([float]$x, [float]$y, [float]$w, [float]$h, [string]$fill, [string]$stroke) {
    $brush = New-Object System.Drawing.SolidBrush([System.Drawing.ColorTranslator]::FromHtml($fill))
    $pen = New-Object System.Drawing.Pen([System.Drawing.ColorTranslator]::FromHtml($stroke), 1.5)
    $graphics.FillRectangle($brush, $x, $y, $w, $h)
    $graphics.DrawRectangle($pen, $x, $y, $w, $h)
    $brush.Dispose(); $pen.Dispose()
    [void]$svg.AppendLine("<rect x='$x' y='$y' width='$w' height='$h' rx='9' fill='$fill' stroke='$stroke' stroke-width='1.5'/>")
}
$nodes = @{}
$edgeLabels = [System.Collections.Generic.List[object]]::new()
function Paint-Layer([int]$y, [int]$h, [string]$label, [string]$english, [string]$fill, [string]$stroke, [array]$items) {
    Paint-Box 28 $y 2104 $h $fill $stroke
    Paint-Text $label 50 ($y + 33) 26 '#23334b' $true
    Paint-Text $english 50 ($y + 78) 17 '#506278'
    $gap = 22
    $start = 300
    $available = 1750
    $w = ($available - ($items.Count - 1) * $gap) / $items.Count
    for ($i = 0; $i -lt $items.Count; $i++) {
        $x = $start + $i * ($w + $gap)
        $top = $y + 24
        $bh = $h - 48
        Paint-Box $x $top $w $bh '#ffffff' $stroke
        $lines = $items[$i].text -split '\|'
        $moduleName = $items[$i].name
        $roles = if ($items[$i].role) { @($items[$i].role -split '\|') } else { @() }
        $fontSize = if ($items.Count -ge 4) { 18 } else { 21 }
        $lineHeight = 27
        $nameHeight = if ($moduleName) { 32 } else { 0 }
        $roleHeight = if ($roles.Count) { 10 + $roles.Count * 24 } else { 0 }
        $contentHeight = $nameHeight + $lines.Count * $lineHeight + $roleHeight
        if ($contentHeight -gt $bh) { throw "Diagram label exceeds node height: $($items[$i].id)" }
        $ty = $top + ($bh - $contentHeight) / 2
        if ($moduleName) { Paint-Text $moduleName ($x + 15) $ty 20 '#23334b' $true; $ty += 32 }
        foreach ($line in $lines) { Paint-Text $line ($x + 15) $ty $fontSize; $ty += $lineHeight }
        if ($roles.Count) { $ty += 10 }
        foreach ($role in $roles) {
            Paint-Text $role ($x + 15) $ty 17 '#506278'
            if ($graphics.MeasureString($role, $fonts['17-False']).Width -gt ($w - 30)) { throw "Diagram description exceeds node width: $($items[$i].id) / $role" }
            $ty += 24
        }
        $nodes[$items[$i].id] = @{ x = $x; y = $top; w = $w; h = $bh; cx = $x + $w / 2; bottom = $top + $bh }
    }
}
function Paint-Arrow([array]$points, [string]$label = '', [float]$lx = 0, [float]$ly = 0, [bool]$dashed = $false) {
    $color = '#536b88'
    $pen = New-Object System.Drawing.Pen([System.Drawing.ColorTranslator]::FromHtml($color), 2.4)
    if ($dashed) { $pen.DashStyle = [System.Drawing.Drawing2D.DashStyle]::Dash }
    $drawingPoints = @($points | ForEach-Object { New-Object System.Drawing.PointF([float]$_[0], [float]$_[1]) })
    $graphics.DrawLines($pen, [System.Drawing.PointF[]]$drawingPoints)
    $a = $points[-2]; $b = $points[-1]
    $angle = [Math]::Atan2($b[1] - $a[1], $b[0] - $a[0])
    $heads = @([System.Drawing.PointF]::new($b[0], $b[1]))
    foreach ($offset in @(-0.48, 0.48)) { $heads += [System.Drawing.PointF]::new(($b[0] - 12 * [Math]::Cos($angle + $offset)), ($b[1] - 12 * [Math]::Sin($angle + $offset))) }
    $brush = New-Object System.Drawing.SolidBrush([System.Drawing.ColorTranslator]::FromHtml($color))
    $graphics.FillPolygon($brush, [System.Drawing.PointF[]]$heads)
    $dash = if ($dashed) { " stroke-dasharray='7 5'" } else { '' }
    $pointText = ($points | ForEach-Object { "$($_[0]),$($_[1])" }) -join ' '
    [void]$svg.AppendLine("<polyline points='$pointText' fill='none' stroke='$color' stroke-width='2.4'$dash/>")
    $headText = ($heads | ForEach-Object { "$($_.X),$($_.Y)" }) -join ' '
    [void]$svg.AppendLine("<polygon points='$headText' fill='$color'/>")
    $pen.Dispose(); $brush.Dispose()
    if ($label) { $edgeLabels.Add(@{ text = $label; x = $lx; y = $ly }) }
}
Paint-Text 'PanelSage | 模块分层与接口' 34 22 36 '#162a45' $true
Paint-Layer 110 180 'L1  表示层' 'Presentation' '#eaf1ff' '#8ba9d6' @(
    @{id='web';name='页面与组件层';text='Next.js App Router|React Components · TypeScript';role='组织页面布局、组件交互与页面状态'},
    @{id='browser';name='浏览器能力适配';text='Monaco Editor|MediaRecorder · Web Speech APIs';role='提供代码编辑、录音与语音输入'},
    @{id='client';name='前端通信与状态工具';text='hooks/ · lib/|api · sse · ws · demo';role='封装请求、连接恢复、本地草稿与演示数据'}
)
Paint-Layer 355 180 'L2  接口适配层' 'Interface Adapters' '#e8f5f5' '#7bb4b4' @(
    @{id='http';name='HTTP 接口适配器';text='FastAPI APIRouter|HTTP JSON · Multipart · Binary';role='接收请求并执行参数与身份校验'},
    @{id='stream';name='流式通信适配器';text='interview_ws|interview.submit_answer_stream';role='传输回答与生成片段，返回会话快照'},
    @{id='channel';name='飞书消息适配器';text='feishu_events · feishu_ws|feishu_cli · feishu_dispatch';role='接收事件、去重并分派入站消息'}
)
Paint-Layer 605 230 'L3  应用层' 'Application' '#f0edff' '#aa9aca' @(
    @{id='command';name='会话命令处理';text='api.interview|interview_operations|creation_recovery';role='协调创建、提交幂等|与状态持久化'},
    @{id='handlers';name='应用请求处理';text='api.resume · api.minutes|api.recording_replay|api.code';role='连接简历、录音、回放|与代码执行模块'},
    @{id='admin';name='应用管理服务';text='admin_*_service|api.auth · api.settings|api.meta · daily_question';role='处理账号配置、管理查询|与每日题'},
    @{id='channelruntime';name='飞书运行时适配器';text='FeishuInterviewRuntime';role='实现通道接口并复用会话命令|对接现有用户、简历与面试状态'}
)
Paint-Layer 905 290 'L4  编排与领域层' 'Orchestration / Domain' '#fff2df' '#cfaa72' @(
    @{id='engine';name='面试引擎';text='InterviewEngine|RetrievalMixin · PlanningMixin|BaguMixin · RuntimeMixin|ContextMixin · ReportMixin';role='统筹题单、追问与评分|推进并校验面试状态'},
    @{id='graph';name='图检索运行时';text='GraphRetrievalRuntime|GraphSeedResolver|GraphRetriever · GraphIndex';role='解析项目检索起点|召回、去重并重排候选题'},
    @{id='orchestrator';name='飞书会话编排器';text='FeishuOrchestrator';role='识别消息意图并分派工具|将作答交给同一面试引擎'},
    @{id='channelport';name='通道运行时接口';text='ChannelRuntime';role='约定用户、会话管理与答题能力|供飞书编排器调用'},
    @{id='core';name='领域规则模块';text='code_judger · recording_replay|resume_review · growth';role='执行判题与录音定位校验|组装简历结构与成长统计'}
)
Paint-Layer 1265 280 'L5  基础设施适配层' 'Infrastructure Adapters' '#edf5e9' '#94b57d' @(
    @{id='llm';name='模型接口与适配器';text='LlmPort|OpenAiLlm · StreamingLlm';role='统一结构化调用、并行调用|与流式输出'},
    @{id='orm';name='数据库访问层';text='SQLAlchemy · db|AdminRepository|AdminAnalyticsRepository';role='管理数据库连接、查询和事务'},
    @{id='state';name='状态与文件存储适配器';text='graph_snapshot · TraceGraphStore|session_checkpoint · redis_client|MemoryStore · question_bank';role='读取图快照，保存检查点与追问轨迹|管理通道记忆与本地题库'},
    @{id='io';name='外部资源适配器';text='mcp_minutes · feishu_openapi|stt · timed_transcription · tts|code_runner · code_sandbox|report_export · report_pdf|resume_analysis_export';role='接入材料、语音与隔离执行环境|将已有报告导出为文档'}
)
Paint-Layer 1615 190 'L6  资源层' 'Resources' '#f0f3f7' '#9da8b6' @(
    @{id='openai';text='OpenAI-compatible API';role='承载项目中的模型推理请求'},
    @{id='sql';text='PostgreSQL / SQLite';role='持久化用户、会话与作答数据'},
    @{id='files';text='Redis · Filesystem|ZIP · JSONL · JSON|PDF · Audio · Logs';role='缓存会话视图|保存图快照、音频与运行记录'},
    @{id='external';text='MCP Server|Feishu · Edge TTS';role='提供外部材料、消息与语音服务'},
    @{id='runner';name='隔离代码执行环境';text='Docker Runner|Python · Java · C++ · Go';role='执行用户代码并限制资源使用'}
)
Paint-Layer 1875 200 '横切模块' 'Cross-cutting' '#edf1f7' '#a1adbf' @(
    @{id='schema';name='配置与数据契约';text='Settings · Pydantic Schemas|InterviewState · PerQuestion';role='统一配置、请求校验与面试状态结构'},
    @{id='policy';name='访问控制与用量管理';text='deps · auth_service · billing|UsageSink · llm_usage_stats';role='校验身份与额度，记录模型调用用量'},
    @{id='trace';name='可观测性与告警';text='TraceMiddleware · LoadAlertMiddleware|metrics · node_trace · system_log|feishu_notify · alert_throttle';role='关联请求和节点追踪，汇总指标与告警'}
)
function Down([string]$from, [string]$to, [int]$rail, [string]$label, [int]$lx, [int]$ly) {
    $a = $nodes[$from]; $b = $nodes[$to]
    Paint-Arrow @(@($a.cx,$a.bottom),@($a.cx,$rail),@($b.cx,$rail),@($b.cx,$b.y)) $label $lx $ly
}
Down 'client' 'http' 316 'HTTP / JSON / Multipart' 720 294
Down 'client' 'stream' 334 'SSE / WebSocket' 1320 328
Down 'http' 'command' 560 'Command handlers' 270 537
Down 'http' 'handlers' 560 '' 0 0
Down 'http' 'admin' 560 '' 0 0
Down 'stream' 'command' 582 '_submit_answer_command' 1060 537
Down 'command' 'engine' 869 'InterviewState' 270 873
Down 'handlers' 'core' 859 'dict / dataclass' 1000 869
$a = $nodes['orchestrator']; $b = $nodes['channelport']
Paint-Arrow @(@(($a.x+$a.w),($a.y+$a.h/2)),@($b.x,($b.y+$b.h/2)))
$a = $nodes['channelport']; $b = $nodes['channelruntime']
Paint-Arrow @(@($a.cx,$a.y),@($a.cx,887),@($b.cx,887),@($b.cx,$b.bottom)) 'start_session / submit_answer' 1530 864
$a = $nodes['channel']; $b = $nodes['orchestrator']
Paint-Arrow @(@(($a.x+$a.w),($a.y+$a.h/2)),@(2098,($a.y+$a.h/2)),@(2098,897),@($b.cx,897),@($b.cx,$b.y)) 'handle_inbound' 1900 843
Down 'engine' 'llm' 1233 'LlmPort' 300 1232
Down 'graph' 'state' 1225 'read_snapshot / retrieve' 1030 1232
Down 'core' 'io' 1243 '' 0 0
Down 'llm' 'openai' 1585 'Chat Completions' 327 1557
Down 'orm' 'sql' 1585 'SQL' 780 1557
Down 'state' 'files' 1585 'JSON / Redis protocol' 1150 1557
Down 'io' 'external' 1567 'JSON-RPC / HTTPS' 1545 1546
Down 'io' 'runner' 1595 'stdin / stdout JSON' 1865 1570
$labelBackground = New-Object System.Drawing.SolidBrush([System.Drawing.ColorTranslator]::FromHtml('#f7f9fc'))
foreach ($label in $edgeLabels) {
    $bounds = $graphics.MeasureString($label.text, $fonts['17-False'])
    $rx = $label.x - 4; $ry = $label.y - 1; $rw = $bounds.Width + 8; $rh = $bounds.Height + 2
    $graphics.FillRectangle($labelBackground, [float]$rx, [float]$ry, [float]$rw, [float]$rh)
    [void]$svg.AppendLine("<rect x='$rx' y='$ry' width='$rw' height='$rh' fill='#f7f9fc'/>")
    Paint-Text $label.text $label.x $label.y 17 '#405570'
}
$labelBackground.Dispose()
[void]$svg.AppendLine('</svg>')
$utf8 = New-Object System.Text.UTF8Encoding($false)
[System.IO.File]::WriteAllText((Join-Path $OutputDirectory 'overview.svg'), $svg.ToString().Replace("`r`n", "`n"), $utf8)
$bitmap.Save((Join-Path $OutputDirectory 'overview.png'), [System.Drawing.Imaging.ImageFormat]::Png)
$graphics.Dispose(); $bitmap.Dispose()
foreach ($font in $fonts.Values) { $font.Dispose() }
Write-Output 'Rendered overview.svg and overview.png'
