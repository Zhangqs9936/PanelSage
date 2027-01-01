"""Generate static architecture evidence without importing application modules.

Run from any directory: python architecture/build_index.py
Only Git blobs from the selected baseline are scanned. No service, model, or database is used.
"""
from __future__ import annotations

import ast
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(__file__).resolve().parent
DEFAULT_REVISION = "444ef5d6670f60fa3036e60b6596a9928ebdb27a"


def expression(node):
    return ast.unparse(node) if node is not None else ""


def literal(node, default=""):
    try:
        return ast.literal_eval(node)
    except (ValueError, TypeError):
        return default


def python_index(path, source):
    tree = ast.parse(source, filename=path)
    aliases = {}
    imports = []
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom):
            module = node.module or ""
            if node.level:
                parts = path.removesuffix(".py").split("/")
                package = parts[1:-1]
                if node.level > 1:
                    package = package[: -(node.level - 1)]
                module = ".".join(package + ([module] if module else []))
            for item in node.names:
                aliases[item.asname or item.name] = module + "." + item.name
                imports.append(module + "." + item.name)
        elif isinstance(node, ast.Import):
            for item in node.names:
                aliases[item.asname or item.name.split(".")[0]] = item.name
                imports.append(item.name)

    def resolved_call(node):
        value = expression(node.func)
        root, dot, tail = value.partition(".")
        return aliases.get(root, root) + (dot + tail if dot else "")

    symbols = []

    def walk_scope(nodes, parent=""):
        for node in nodes:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                name = parent + node.name
                calls = sorted({resolved_call(child) for child in ast.walk(node)
                                if isinstance(child, ast.Call)})
                symbols.append({
                    "name": name, "kind": type(node).__name__,
                    "line": node.lineno, "end_line": node.end_lineno,
                    "signature": expression(node.args) if hasattr(node, "args") else "",
                    "returns": expression(getattr(node, "returns", None)),
                    "doc": ast.get_docstring(node) or "", "calls": calls,
                })
                walk_scope(node.body, name + ".")

    walk_scope(tree.body)
    prefix = ""
    router_dependencies = []
    for node in tree.body:
        if isinstance(node, ast.Assign) and isinstance(node.value, ast.Call):
            if expression(node.value.func) == "APIRouter":
                for key in node.value.keywords:
                    if key.arg == "prefix":
                        prefix = literal(key.value)
                    if key.arg == "dependencies":
                        router_dependencies.append(expression(key.value))
    routes = []
    for node in tree.body:
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        for decorator in node.decorator_list:
            if not isinstance(decorator, ast.Call) or not isinstance(decorator.func, ast.Attribute):
                continue
            method = decorator.func.attr
            if expression(decorator.func.value) not in {"router", "app"}:
                continue
            if method not in {"get", "post", "put", "patch", "delete", "websocket"}:
                continue
            route_path = prefix + literal(decorator.args[0])
            symbol = next(item for item in symbols if item["name"] == node.name)
            routes.append({
                "method": method.upper(), "path": route_path, "file": path,
                "line": node.lineno, "handler": node.name,
                "signature": expression(node.args),
                "response_model": next((expression(k.value) for k in decorator.keywords
                                        if k.arg == "response_model"), expression(node.returns)),
                "dependencies": router_dependencies,
                "calls": [call for call in symbol["calls"] if call.startswith("app.")
                          and call not in {"app.get", "app.post"}],
            })
    return {"imports": sorted(set(imports)), "symbols": symbols, "routes": routes}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--revision", default=DEFAULT_REVISION)
    args = parser.parse_args()
    commit = subprocess.check_output(["git", "rev-parse", args.revision], cwd=ROOT, text=True).strip()
    paths = subprocess.check_output(["git", "ls-tree", "-r", "--name-only", commit],
                                    cwd=ROOT, text=True).splitlines()
    paths = [name for name in paths if name != "ARCHITECTURE.md" and not name.startswith("architecture/")]
    rows = []
    routes = []
    frontend = {}
    for name in paths:
        raw = subprocess.check_output(["git", "show", f"{commit}:{name}"], cwd=ROOT)
        row = {"path": name, "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()}
        try:
            source = raw.decode("utf-8-sig")
            if "\x00" in source:
                raise UnicodeError("binary")
        except UnicodeError:
            row["mode"] = "binary-metadata"
            rows.append(row)
            continue
        row.update(mode="text", lines=len(source.splitlines()))
        if name.endswith(".py"):
            row.update(python_index(name, source))
            routes.extend(row["routes"])
        elif name.endswith((".ts", ".tsx", ".mjs")):
            row["imports"] = sorted(set(re.findall(
                r'^\s*import\s+(?:[\w*{},\s]+\s+from\s+)?[\'"]([^\'"\r\n]+)[\'"]',
                source, re.MULTILINE)))
            row["exports"] = re.findall(r"export\s+(?:default\s+)?(?:async\s+)?(?:function|class|type|interface|const)\s+(\w+)", source)
            row["api_literals"] = sorted(set(re.findall(r"(/(?:api|ws)/[^\"'`\s]*)", source)))
            frontend[name] = row["api_literals"]
        rows.append(row)

    def normalized(path):
        path = re.sub(r"\$\{[^}]+\}|\{[^}]+\}", "{}", path)
        return path.split("?")[0].rstrip("/")

    for route in routes:
        route["frontend_path_matches"] = sorted(name for name, literals in frontend.items()
                                                if any(normalized(x) == normalized(route["path"])
                                                       for x in literals))
    payload = {"commit": commit, "file_count": len(rows), "files": rows, "routes": routes}
    (OUT / "source-index.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    lines = ["# HTTP / SSE / WebSocket 接口索引", "", f"基准提交：`{commit}`。由 Python AST 静态提取，不启动应用。", "",
             "`前端路径匹配` 仅表示同形路径字符串出现；不证明 HTTP 方法、运行时可达性或参数契约一致。动态组合路径需要结合正文和源码阅读。", "",
             "| 协议／方法 | 路径 | 处理器与代码位置 | 返回声明 | 前端路径匹配 |", "|---|---|---|---|---|"]
    for route in routes:
        source_path = "../" + quote(route["file"], safe="/")
        refs = "<br>".join(f"`{p}`" for p in route["frontend_path_matches"]) or "—"
        response = (route["response_model"] or "未声明模型").replace("|", "\\|")
        lines.append(f"| {route['method']} | `{route['path']}` | [{route['handler']}:{route['line']}]({source_path}#L{route['line']}) | `{response}` | {refs} |")
    lines.extend(["", "## 请求契约与直接调用", "", "仅展示装饰器和处理器的静态契约；被调用函数内部依赖见 `source-index.json`。", ""])
    for route in routes:
        lines.extend([f"### {route['method']} {route['path']}", "", "```python", f"{route['handler']}({route['signature']})", "```", "",
                      "直接内部调用：" + (", ".join(f"`{x}`" for x in route["calls"]) or "由方法调用或局部逻辑处理") + "。", ""])
    (OUT / "INTERFACES.md").write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8", newline="\n")
    coverage = ["# 源码清单与阅读边界", "", f"基准：`{commit}`；Git 跟踪文件 {len(rows)} 个。", "",
                "此清单记录静态扫描覆盖，不等同于每行代码均经过人工正确性审查。", "",
                "- Python：逐文件读取、AST 解析、符号／调用／路由提取。", "- TypeScript / TSX：逐文件读取、依赖／导出／接口字面量提取；架构关键路径另行对照源代码。",
                "- 配置、脚本、测试、文档：纳入清单，按与架构的关联读取。", "- 锁文件、静态内容和二进制：记录依赖或元数据；不将其等同于运行时模块。",
                "- 原有工作树未提交修改、其他实验分支、远程部署的实际状态：不属于本提交架构基准。", "",
                "完整 SHA-256、行数、Python 符号／调用和 TypeScript 依赖见 `source-index.json`。", "",
                "| 文件 | 行数／字节 | 结构扫描 |", "|---|---:|---|"]
    for row in rows:
        mode = "Python AST" if "symbols" in row else "TS 依赖与接口" if "api_literals" in row else "文本清单" if row["mode"] == "text" else "二进制元数据"
        coverage.append(f"| [{row['path']}](../{quote(row['path'], safe='/')}) | {row.get('lines', str(row['bytes']) + ' B')} | {mode} |")
    (OUT / "COVERAGE.md").write_text("\n".join(coverage) + "\n", encoding="utf-8", newline="\n")
    modules = ["# 模块与内部接口索引", "", f"基准：`{commit}`。", "",
               "按源码文件列出符号和显式导入。Python 导入包含函数内部的条件导入；静态调用不是动态分派证明。", "",
               "Python 类方法的完整签名、私有方法和调用表达式见 `source-index.json`；下表只列模块级公开符号。", ""]
    for prefix in ("backend/app/", "frontend/", "evaluation/", "backend/checks/", "backend/scripts/"):
        modules.extend(["## " + prefix, "", "| 模块 | 公开接口／导出 | 内部依赖 |", "|---|---|---|"])
        for row in rows:
            if not row["path"].startswith(prefix) or not row["path"].endswith((".py", ".ts", ".tsx", ".mjs")):
                continue
            names = row.get("exports", [s["name"] for s in row.get("symbols", [])
                                       if "." not in s["name"] and not s["name"].startswith("_")])
            deps = [dep for dep in row.get("imports", [])
                    if dep.startswith(("app.", "evaluation.", "@/", "."))]
            fmt = lambda values: "<br>".join("`" + value.replace("|", "\\|") + "`" for value in values) or "—"
            modules.append(f"| [{row['path']}](../{quote(row['path'], safe='/')}) | {fmt(names)} | {fmt(deps)} |")
        modules.append("")
    (OUT / "MODULES.md").write_text("\n".join(modules).rstrip() + "\n", encoding="utf-8", newline="\n")
    diagrams = ["# PanelSage 架构图", "", f"基准：`{commit}`。", "",
                "总览对应逻辑职责；核心图对应调用／组合／明确标注的数据关系；部署图对应进程与资源。", "",
                "固定同层对齐版本：[PNG](overview.png) / [SVG](overview.svg)。", ""]
    for filename, title in (("overview.mmd", "逻辑分层总览"),
                            ("core-dependencies.mmd", "核心模块与内部接口"),
                            ("deployment.mmd", "部署与外部协议")):
        content = (OUT / filename).read_text(encoding="utf-8").rstrip()
        diagrams.extend(["## " + title, "", "```mermaid", content, "```", ""])
    (OUT / "DIAGRAMS.md").write_text("\n".join(diagrams), encoding="utf-8", newline="\n")
    print(json.dumps({"commit": commit, "files": len(rows),
                      "python": sum("symbols" in x for x in rows),
                      "typescript": sum("api_literals" in x for x in rows),
                      "routes": len(routes), "outputs": ["source-index.json", "INTERFACES.md", "COVERAGE.md", "MODULES.md", "DIAGRAMS.md"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
