<div align="center">

# HTML Review Skill

**Point at any element in any HTML file. Hand your AI coding agent exact DOM targets. Auto-verify every revision.**

[![License: MIT](https://img.shields.io/badge/License-MIT-176b5b.svg)](./LICENSE)
[![Local-First](https://img.shields.io/badge/Privacy-100%25%20Local--First-0f172a.svg)](#security--trust-boundary)
[![Zero Dependencies](https://img.shields.io/badge/Runtime-Single%20HTML%20File-2563eb.svg)](#quick-start-30-seconds)
[![Agents](https://img.shields.io/badge/Works%20With-Claude%20Code%20%7C%20Codex%20%7C%20Cursor%20%7C%20Antigravity-176b5b.svg)](#agent-installation)

**English** · [简体中文](./README_ZH.md)

<br />

![HTML Review Skill — Visual Review Studio for Any HTML File](./docs/images/hero-banner.png)

</div>

---

## Works With Any HTML File — Not Just Prototypes

AI coding agents can generate rich HTML in seconds, but iterating on it through chat breaks down fast: *"make that blue button on the top right bigger, move the second card down, and fix the header spacing"* forces the model to guess which element you meant.

**HTML Review Skill** gives you a zero-dependency, single-file local visual review studio (`editor.html`) paired with a structured AI agent skill (`SKILL.md`). Use it on **any HTML artifact** you build or iterate on with AI:

- **Landing Pages & Marketing Microsites** — pinpoint hero CTAs, pricing tiers, copy tweaks, and spacing issues
- **SaaS Dashboards & Admin Consoles** — annotate multi-route (`#/...`) views, tables, charts, and modals without breaking interactive JS
- **Interactive Data Reports & Visualizations** — review long scrollable reports (up to 60,000px height) with zero annotation drift
- **HTML Slide Decks & Pitch Presentations** — jump across slides cleanly while keeping comments anchored per slide
- **HTML Email Templates & Documentation Pages** — inspect exact DOM nodes and verify every text/style change after revision
- **Product Prototypes & UI Demos** — iterate across multiple rounds (`v1 → v2 → v3`) while tracking what is open vs resolved

![Why Text-Only Chat Feedback Breaks and How the HTML Review Skill Loop Fixes It](./docs/images/workflow-loop.png)

---

## Live Studio Interface

Your original HTML runs untouched in its own runtime layer (`iframe`), while all visual annotations live in an isolated review overlay. Switch seamlessly between interacting with the page (`E`) and annotating it (`T` Target / `A` Arrow / `R` Box / `V` Select / `H` Pan).

![HTML Review Studio Interface Preview](./docs/images/editor-preview.png)

---

## Key Features (MIT Open-Source Core)

- **Dual-Layer Architecture (Runtime + Review Overlay)** — keeps scripts, animations, forms, and Hash routes (`#/route`) running live without mutating your source HTML.
- **Exact DOM Target Capture** — clicking any element in Target mode (`T`) snapshots its `route`, `id`, `testId`, CSS `selector`, `ancestorPath`, `htmlSnippet`, text content, `bbox`, and viewport size.
- **Structured AI Review Package (`v2.3`)** — exports a clean JSON handoff bundle (`sourceHtml`, `remarks`, per-route `pages`, `frameSize`, `pageOrigin`, real `SHA-256` hash, and `statusCounts`) ready for any AI coding agent.
- **Live DOM Revision Verification** — import the AI's revised HTML side-by-side to run real DOM target hit checks (detecting changed vs unchanged vs missing targets), DOM interactive control counts, and an injected runtime JS error collector.
- **Annotation Status Machine & Multi-Round Tracking** — every comment has a permanent UUID (`uid`) and lifecycle status (`open` / `resolved` / `wont_fix`), with canvas filtering and round lineage (`parentReviewId`, `revisionRound`).
- **Multi-File IndexedDB Drafts** — auto-saves up to 10 separate HTML review sessions locally by `SHA-256`, restores your exact active route on reload, and alerts immediately if storage fails.
- **Long Pages & Nested Scroll Anchoring** — expands tall HTML documents up to `60,000px` and tracks `scrollAnchor` offsets for scrollable containers (sidebars, mobile shells, tables) so annotations never drift.
- **Built-In Voice Dictation** — works out of the box in Chrome/Edge via the browser's native Web Speech API (zero setup), and automatically connects to local offline speech engines (`127.0.0.1:4177` / `4176`) if installed.
- **Standalone Offline Review Preview** — export a single self-contained `_AI审阅版.html` preview file (double-click via `file://` to share with teammates) complete with route selector, fit-to-screen zoom, and resolved-comment toggle.

---

## Quick Start (30 Seconds)

### Option 1: Double-Click Launcher (No Terminal Needed)

1. Clone or download this repository.
2. **macOS**: double-click [`start-mac.command`](./start-mac.command)
3. **Windows**: double-click [`start-win.bat`](./start-win.bat)
4. Your browser opens `http://127.0.0.1:4174/editor.html` automatically.
5. Click **Import HTML** and try [`examples/saas-dashboard-v1.html`](./examples/saas-dashboard-v1.html), annotate a button, export the AI Review Package, then import [`examples/saas-dashboard-v2.html`](./examples/saas-dashboard-v2.html) via **Import Revision** to see live DOM verification in action!

### Option 2: CLI Launcher

```bash
git clone https://github.com/eirc01-wu/html-review-skill.git
cd html-review-skill
./scripts/serve.sh --root . --open
```

> **Note**: Always open `editor.html` via `http://127.0.0.1:<port>/editor.html` (localhost). Opening `editor.html` directly via `file://` restricts cross-frame DOM access in browsers. Only exported **Review Preview** HTML files are meant to be opened via `file://`.

---

## Agent Installation

Copy this repository into your AI coding agent's skills directory so it automatically understands `SKILL.md`, `scripts/inspect-prototype.py`, and the AI Review Package `v2.3` contract:

| AI Coding Agent | Skill Directory |
| --- | --- |
| **Claude Code** | `~/.claude/skills/html-review-skill/` |
| **OpenAI Codex** | `~/.codex/skills/html-review-skill/` |
| **Cursor** | `~/.cursor/skills/html-review-skill/` |
| **Antigravity / Shared `.agents`** | `~/.agents/skills/html-review-skill/` |
| **OpenCode** | `<workspace>/.opencode/skills/html-review-skill/` |

### Example Agent Workflow

1. Review any HTML file in the studio and export `<name>_AI审阅包.json`.
2. Tell your AI coding agent:
   > *"Read `<name>_AI审阅包.json` with `scripts/inspect-prototype.py --open-only --extract-html work.html`, apply `remarks` and all `open` annotations using their exact `target` DOM metadata, and write the updated single-file HTML to `<name>_v2.html` without overwriting the original."*
3. Click **Import Revision** in the studio to compare `v1` vs `v2` side-by-side and verify DOM target updates + zero uncaught runtime JS errors.

---

## Core (MIT Free) vs Pro Bundle

The **MIT Core** in this repository gives you the complete visual HTML review & verification loop for free. For product managers and builders who want a turn-key, zero-friction kit, the optional **Pro Bundle** adds:

| Capability | Core (MIT · Free) | Pro Bundle (One-Time) |
| --- | :---: | :---: |
| Visual HTML Review Studio (`editor.html`) for any HTML file | ✅ | ✅ |
| Exact DOM Target Capture + AI Review Package `v2.3` | ✅ | ✅ |
| Live DOM Revision Verification + Runtime JS Error Detector | ✅ | ✅ |
| Multi-File IndexedDB Drafts + Status Machine (`open/resolved/wont_fix`) | ✅ | ✅ |
| Mac / Windows Double-Click Launchers + Browser Web Speech API | ✅ | ✅ |
| **Offline macOS Apple Speech** (zero-Python native app) + **Whisper** fallback | — | ✅ |
| **`editor-ready-html` Bundler Skill** (packs multi-file HTML projects + prevents blank screens) | — | ✅ |
| **3 Production-Grade Interactive HTML Templates** (SaaS Analytics, Mobile H5, AI Workspace Portal) | — | ✅ |
| **One-Click Multi-Agent Installer** + **5-Minute Quickstart Guide** + **10 AI Revision Prompt Cards** | — | ✅ |

> **Pro Bundle Availability**: Currently finalizing launch checkout (early bird **$7** / regular **$12** one-time purchase). Star or Watch this repository to get notified when checkout goes live.

---

## Helper Scripts & Self-Tests

```bash
# Inspect an AI Review Package, filter open items, and extract sourceHtml in one command
python3 scripts/inspect-prototype.py review_package.json --open-only --extract-html source_work.html

# Run the full automated verification suite (JS syntax, parser E2E, privacy scan)
python3 scripts/test_core.py
```

---

## Security & Trust Boundary

- **100% Local-First**: zero cloud uploads, zero telemetry, zero external CDN dependencies. All drafts remain inside your browser's local IndexedDB.
- **Same-Origin Iframe Note**: to read exact DOM selectors, bounding boxes, and nested scroll offsets, `editor.html` renders the imported HTML inside a local `sandbox="allow-same-origin allow-scripts ..."` iframe. Only import local or trusted AI-generated HTML files—do not open untrusted third-party HTML inside the studio.

## License

[MIT](./LICENSE) © 2026 HTML Review Skill Contributors
