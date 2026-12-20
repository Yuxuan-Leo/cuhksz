#!/usr/bin/env python3
"""Static self-check for single-file interactive HTML deliverables.

Usage:
    python scripts/verify_html.py path/to/output.html
    python scripts/verify_html.py path/to/output.html --json

It checks the hard "single file / zero external runtime dependency" constraints
and prints useful quality signals (rAF, keyboard, TODO markers, external links).
Runtime behavior and visual layout still need a browser check.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

EXTERNAL_PATTERNS = [
    (r"<script\b[^>]*\bsrc\s*=", "外部 <script src>"),
    (r"<link\b[^>]*rel\s*=\s*['\"]?stylesheet", "外部样式表 <link rel=stylesheet>"),
    (r"<img\b[^>]*\bsrc\s*=\s*['\"]?(?:https?:)?//", "外部图片 <img src=http(s)>"),
    (r"@import\s+(?:url\()?\s*['\"]?(?:https?:)?//", "CSS @import 外链"),
    (r"\bfetch\s*\(", "fetch() 运行时请求"),
    (r"\bXMLHttpRequest\b", "XMLHttpRequest 运行时请求"),
    (r"<iframe\b[^>]*\bsrc\s*=", "外部 <iframe src>（成品应为单文件，不应嵌套外链页）"),
    (r"<object\b|<embed\b", "object/embed 外部嵌入"),
]


def check(path: Path) -> dict:
    text = path.read_text(encoding="utf-8", errors="replace")
    errors: list[str] = []
    warnings: list[str] = []
    info: dict = {}

    if not text.strip():
        errors.append("文件为空")
    if not re.search(r"<meta[^>]+name=['\"]viewport['\"]", text, re.I):
        errors.append("缺少 <meta name=\"viewport\">，移动端无法正确缩放")

    for pattern, label in EXTERNAL_PATTERNS:
        hits = re.findall(pattern, text, re.I)
        if hits:
            errors.append(f"{label}（{len(hits)} 处）")

    info["html_bytes"] = path.stat().st_size
    info["script_blocks"] = len(re.findall(r"<script\b", text, re.I))
    info["style_blocks"] = len(re.findall(r"<style\b", text, re.I))
    info["svg"] = len(re.findall(r"<svg\b", text, re.I))
    info["buttons"] = len(re.findall(r"<button\b", text, re.I))
    info["tables"] = len(re.findall(r"<table\b", text, re.I))
    info["uses_raf"] = bool(re.search(r"requestAnimationFrame\s*\(", text))
    info["uses_setInterval"] = bool(re.search(r"\bsetInterval\s*\(", text))
    info["has_keyboard"] = bool(re.search(r"ArrowLeft|ArrowRight|keydown", text))
    info["has_progress"] = bool(re.search(r"progress|进度", text, re.I))

    if not info["uses_raf"]:
        warnings.append("未见 requestAnimationFrame：若是静态课件可忽略；算法动图应补上 rAF")
    if info["uses_setInterval"]:
        warnings.append("出现 setInterval：请确认它没有被用作帧动画循环")
    if not info["has_keyboard"]:
        warnings.append("未见键盘事件（ArrowLeft/ArrowRight/keydown）")
    todos = re.findall(r"TODO|FIXME|PLACEHOLDER", text)
    if todos:
        warnings.append(f"残留占位标记 {len(todos)} 处（TODO/FIXME/PLACEHOLDER）")
    ext_links = re.findall(r"<a\b[^>]*\bhref\s*=\s*['\"]https?://[^'\"]+", text, re.I)
    if ext_links:
        warnings.append(f"存在 {len(ext_links)} 个外部超链接 <a>：不是运行时依赖，但请确认确实需要")
    if re.search(r"<img\b", text, re.I) and not re.search(r"<img\b[^>]*\bsrc\s*=\s*['\"]data:", text, re.I):
        warnings.append("存在非 data: 的 <img>：请确认它已内联为 data URI")

    info["todos"] = len(todos)
    info["external_links"] = len(ext_links)
    return {"file": str(path), "errors": errors, "warnings": warnings, "info": info}


def main() -> int:
    ap = argparse.ArgumentParser(description="Static check for a single-file interactive HTML")
    ap.add_argument("html", help="path to the .html file")
    ap.add_argument("--json", action="store_true", help="print machine-readable JSON")
    args = ap.parse_args()

    path = Path(args.html).expanduser().resolve()
    if not path.exists():
        print(f"ERROR: file not found: {path}")
        return 2
    if path.suffix.lower() not in (".html", ".htm"):
        print(f"WARN: {path.name} is not .html/.htm", file=sys.stderr)

    result = check(path)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"file: {result['file']}")
        print(f"size: {result['info']['html_bytes']} bytes")
        print(
            "structure: "
            f"script={result['info']['script_blocks']} style={result['info']['style_blocks']} "
            f"svg={result['info']['svg']} button={result['info']['buttons']} table={result['info']['tables']}"
        )
        print(
            "signals: "
            f"rAF={result['info']['uses_raf']} setInterval={result['info']['uses_setInterval']} "
            f"keyboard={result['info']['has_keyboard']} progress={result['info']['has_progress']}"
        )
        for e in result["errors"]:
            print("ERROR:", e)
        for w in result["warnings"]:
            print("WARN:", w)
        if not result["errors"]:
            print("PASS: static hard checks passed (still verify rendering and interactions in a browser)")
    return 1 if result["errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
