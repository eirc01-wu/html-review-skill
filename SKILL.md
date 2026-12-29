---
name: html-review-skill
description: |
  Local-first visual review studio and agent skill for ANY HTML file (landing pages, SaaS dashboards,
  interactive data reports, HTML slide decks, email templates, prototypes, and local web demos).
  Launch the standalone HTML reviewer, inspect annotated HTML or AI Review Package v2.3 JSON, apply
  targeted DOM edits without breaking unrelated sections, and verify revisions.

  Triggers when user mentions:
  - "html review" / "review this html" / "annotate html"
  - "html批改器" / "HTML 批改器" / "批改 HTML"
  - "AI review package" / "AI 审阅包" / "AI 修改包"
  - "annotated HTML" / "标注版 HTML"
  - "apply review annotations" / "按标注修改"
metadata:
  author: "HTML Review Skill Contributors"
  license: "MIT"
  revision: "v1.0.1-core"
---

# HTML Review Skill (Core)

A local-first, single-file visual review studio (`editor.html`) and structured handoff contract for iterating on **any HTML file** with AI coding agents (Claude Code, OpenAI Codex, Cursor, Antigravity, OpenCode).

Works across **landing pages, SaaS dashboards, interactive reports, HTML slide decks, email templates, marketing microsites, and product prototypes**.

## Core Capabilities

- **Dual-Layer Review**: Imported HTML executes in an isolated `iframe` runtime layer (preserving scripts, forms, interactions, and Hash routes `#/...`), while comments, arrows, boxes, and element highlights live in an independent overlay layer without mutating source HTML.
- **Exact DOM Target Capture**: Target mode (`T`) captures `route`, `id`, `testId`, CSS `selector`, `ancestorPath`, `htmlSnippet`, text content, `bbox`, and viewport size.
- **AI Review Package (`prototype-ai-package` v2 / `schemaVersion: "2.3"`)**: Exports `sourceHtml`, global `remarks`, per-route `pages`, `frameSize`, `pageOrigin`, real `SHA-256` hash, `statusCounts`, and optional `voiceRaw` / `voiceSegments`.
- **Multi-Round State Machine**: Stable UUIDs (`uid`) + `open` / `resolved` / `wont_fix` statuses + IndexedDB multi-file drafts (up to 10 files) + revision lineage (`parentReviewId`, `revisionRound`).
- **Live DOM Revision Verification**: Importing a revised HTML runs side-by-side comparison, real DOM target matching (changed / unchanged / missing), DOM control count checks, and an uncaught runtime JS error collector.
- **Zero-Install Voice Input**: Uses browser-native Web Speech API automatically when no local speech server is running, while remaining compatible with optional local loopback speech engines (`127.0.0.1:4177` / `4176`).

## Quick Start & File Conventions

- Launch locally (required; do not open `editor.html` via `file://`):
  - CLI: `./scripts/serve.sh --root <workspace> --open` (picks a free port starting at `4174` and serves `/editor.html`)
  - macOS double-click: `start-mac.command`
  - Windows double-click: `start-win.bat`
- Exported **Review Preview** HTML files (`_AI审阅版.html`) are self-contained via `srcdoc` and can be opened directly via `file://`.
- Never overwrite the user's original HTML file; write revised outputs to a new versioned file (e.g., `<name>_v2.html`).

## Agent Workflow

1. **Confirm inputs**: Read the provided HTML file, annotated HTML, or AI Review Package JSON. Never overwrite originals.
2. **Launch editor if user wants visual review**: Run `./scripts/serve.sh --root <workspace> --open` and share the live `http://127.0.0.1:<port>/editor.html` URL.
3. **Inspect review package**: Run:
   ```bash
   python3 scripts/inspect-prototype.py <package.json> --open-only --extract-html <work.html>
   ```
   - Apply global `remarks` first.
   - Then process each route in `pages` for annotations with `status === "open"` (or omitted); **do not** re-apply `resolved` or `wont_fix` items.
   - Locate target elements primarily via `target.route`, `id`, `testId`, `selector`, `ancestorPath`, `htmlSnippet`, and `text`; fall back to canvas coordinates minus `pageOrigin` (`700, 450`) only when `target` is absent.
   - Treat `color` / `width` / `size` (annotation marker styles) and `scrollAnchor` (nested scroll display compensation) as non-functional metadata — never copy them into page CSS unless explicitly requested in `text` or `remarks`.
   - Treat `voiceRaw` / `voiceSegments` / `remarksVoiceRaw` as disambiguation context only; `text` and `remarks` are authoritative.
4. **Output & verify**: Save the complete updated HTML as a new file, verify syntax/structure, and remind the user to click **Import Revision** in the studio to run side-by-side DOM verification.

## Helper Scripts

- `scripts/serve.sh` / `scripts/serve.py`: Local loopback static server mapping `/editor.html` directly to this skill's studio.
- `scripts/inspect-prototype.py <file> [--open-only] [--extract-html OUT] [--compact]`: Safely parses HTML/JSON review artifacts and extracts `sourceHtml`.
- `scripts/test_core.py`: Validates JS syntax, end-to-end parser behavior, and zero sensitive-string leaks.

## Security & Trust Boundary

- `editor.html` uses `sandbox="allow-same-origin allow-scripts ..."` so it can inspect DOM targets and nested scroll offsets locally. Only open local or trusted AI-generated HTML files.
- All files and drafts remain 100% local; never upload user files to external services.
