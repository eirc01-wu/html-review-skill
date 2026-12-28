---
name: html-review-skill
description: HTML Review Studio for visual, structured review of AI-generated HTML prototypes.
---
# HTML Review Skill (Core v1.0)

Works with **Claude Code, OpenAI Codex, Cursor, Antigravity, and OpenCode**.

触发词 / Trigger words include `HTML 批改器`, `HTML review`, `原型编辑器`, `prototype review`, `AI 审阅包`, and `AI review package`.

## Workflow
1. Open an AI-generated single-file HTML in `editor.html`.
2. Add overall remarks, element targets, arrows, or rectangles. Browser Web Speech API (`zh-CN`) is used automatically when local speech services are unavailable.
3. Export the `prototype-ai-package` v2 package with `schemaVersion: "2.3"`.
4. Ask your coding agent to apply open annotations only, preserve routes and interactions, then import the revised HTML for live DOM validation.

The package records `sourceHtml`, SHA-256, route-aware `pages`, stable `uid`, `status` (`open`, `resolved`, `wont_fix`), target selectors, geometry, and optional voice segments. Treat confirmed `text` and `remarks` as requirements.

## Start
- macOS or Linux: `scripts/serve.sh --open`
- macOS double-click: `start-mac.command`
- Windows double-click: `start-win.bat`
- Python: `python3 scripts/serve.py --open`

The editor is MIT licensed, self-contained, and compatible with `prototype-ai-package` v2 / schema 2.3.
