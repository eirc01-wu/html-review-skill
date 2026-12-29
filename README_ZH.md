<div align="center">

# HTML Review Skill（HTML 可视化批改器）

**适用于任意 AI 生成的 HTML 文件：直接圈选页面元素，把精确 DOM 目标交给 AI，改完自动验收。**

[![License: MIT](https://img.shields.io/badge/License-MIT-176b5b.svg)](./LICENSE)
[![Local-First](https://img.shields.io/badge/Privacy-100%25%20本地离线-0f172a.svg)](#安全与信任边界)
[![Zero Dependencies](https://img.shields.io/badge/Runtime-单文件零依赖-2563eb.svg)](#30-秒快速开始)
[![Agents](https://img.shields.io/badge/适配-Claude%20Code%20%7C%20Codex%20%7C%20Cursor%20%7C%20Antigravity-176b5b.svg)](#安装到-ai-编码工具)

[English](./README.md) · **简体中文**

<br />

![HTML Review Skill — 适用于任意 HTML 文件的可视化批改闭环](./docs/images/hero-banner.png)

</div>

---

## 适用所有 HTML 文件，而不仅仅是产品原型

现在用 AI 生成 HTML 只要几秒钟，但只要进入**改细节**环节就会迅速失控——靠聊天框打字描述“把右上角那个蓝色按钮改大、第二张卡片往下挪一点”，AI 往往只能盲猜位置，越改越乱。

**HTML Review Skill** 提供了一套零外部依赖的单文件本地可视化批改器（`editor.html`）+ 标准化 AI Agent Skill（`SKILL.md`），适用于**任何你用 AI 生成或迭代的 HTML 文件**：

- **落地页与营销单页（Landing Pages）** — 精准标注 Hero 标题、CTA 按钮、定价卡片和排版间距
- **SaaS 数据看板与后台系统（Dashboards）** — 保留完整 JS 交互与多页 Hash 路由（`#/...`），逐页独立批注
- **交互式数据报告与可视化页面（Reports）** — 完整展开高达 `60,000px` 的超长页面，批注永不漂移
- **HTML 幻灯片与汇报 Deck（Slide Decks）** — 自动桥接翻页滚动，逐页标注修改意见
- **HTML 邮件模板与文档页（Email / Docs）** — 锁定精确 DOM 节点，改完自动核对是否按要求落地
- **产品原型与 UI 交互 Demo（Prototypes）** — 支撑 `v1 → v2 → v3` 多轮返工验收与批注状态追踪

![为什么纯文字改稿容易翻车以及 HTML Review Skill 的四步闭环](./docs/images/workflow-loop.png)

---

## 编辑器实景界面

原 HTML 在独立运行层（`iframe`）中原样保持交互，批注、箭头、框选与整体备注保存在独立覆盖层，绝不污染原代码。快捷键一键切换交互（`E`）、元素定位（`T`）、箭头（`A`）、框选（`R`）、选择移动（`V`）与画布平移（`H`）。

![HTML Review Studio 实时界面截图](./docs/images/editor-preview.png)

---

## 核心特性（MIT 免费开源 Core 版）

- **原页面运行层 + 独立批改层**：原 HTML 的脚本、表单、动效与多页 Hash 路由全部原样运行，不改动原文件。
- **精准 DOM 元素采集**：定位模式（`T`）点击任意元素，自动采集 `route`、`id`、`testId`、CSS `selector`、`ancestorPath`、`htmlSnippet`、文本与 `bbox` 坐标。
- **结构化 AI 审阅包（v2.3）**：一键导出包含 `sourceHtml`、`remarks`、按路由分组的 `pages`、`frameSize`、`pageOrigin`、真实 `SHA-256` 校验与 `statusCounts` 的标准 JSON。
- **修改版实时 DOM 验收**：点击「导入修改版」双栏对比原版/新版，自动对所有待修改目标执行真实 DOM 查找（标出已变化 / 未变化 / 未命中），并捕获修改版运行期 JS 报错。
- **批注状态机与多轮迭代**：每条批注拥有永久 UUID（`uid`）和状态（`open` / `resolved` / `wont_fix`），支持侧栏筛选、画布隐藏已解决、保留整体备注与轮次链（`parentReviewId` / `revisionRound`）。
- **IndexedDB 多文件草稿**：按源文件 `SHA-256` 本地分槽保存最近 10 份草稿，刷新后恢复草稿同步回到原活动路由。
- **超长页面与内部滚动锚定**：支持最高 `60,000px` 长页整页展开，以及手机壳/侧栏等内部滚动区的 `scrollAnchor` 差值补偿。
- **开箱即用语音批注**：支持浏览器原生 Web Speech API 免安装语音输入（Chrome / Edge 零配置可用），同时也兼容本机离线语音服务（`127.0.0.1:4177` / `4176`）。
- **离线审阅预览导出**：导出的 `_AI审阅版.html` 为自包含单文件，直接双击 `file://` 即可发给同事离线查看（内置路由切换、适配缩放与已解决开关）。

---

## 30 秒快速开始

### 方式一：双击启动（无需敲终端命令）
1. 克隆或下载本仓库。
2. **macOS**：直接双击 [`start-mac.command`](./start-mac.command)
3. **Windows**：直接双击 [`start-win.bat`](./start-win.bat)
4. 浏览器自动打开 `http://127.0.0.1:4174/editor.html`。
5. 点击「导入 HTML」试玩 [`examples/saas-dashboard-v1.html`](./examples/saas-dashboard-v1.html)，圈选按钮导出审阅包，再用「导入修改版」载入 [`examples/saas-dashboard-v2.html`](./examples/saas-dashboard-v2.html) 体验实时 DOM 验收。

### 方式二：命令行启动
```bash
git clone https://github.com/eirc01-wu/html-review-skill.git
cd html-review-skill
./scripts/serve.sh --root . --open
```

> **提示**：编辑器本体 `editor.html` 必须经 `http://127.0.0.1:<port>/editor.html` 打开（`file://` 下浏览器会限制跨帧读取 DOM）；仅导出的「审阅预览 HTML」支持双击 `file://` 离线查看。

---

## 安装到 AI 编码工具

将本仓库复制到你使用的 AI 工具技能目录，AI 即可自动读取 `SKILL.md` 并调用 `scripts/inspect-prototype.py` 消费审阅包：

| AI 编码工具 | 推荐安装目录 |
| --- | --- |
| **Claude Code** | `~/.claude/skills/html-review-skill/` |
| **OpenAI Codex** | `~/.codex/skills/html-review-skill/` |
| **Cursor** | `~/.cursor/skills/html-review-skill/` |
| **Antigravity / 通用 `.agents`** | `~/.agents/skills/html-review-skill/` |
| **OpenCode** | `<工作区>/.opencode/skills/html-review-skill/` |

---

## Core（免费开源）vs Pro 套装对比

本仓库的 **Core 版** 采用 MIT 协议永久免费，已包含完整的 HTML 批改与 DOM 验收闭环。如果你想省去环境折腾、拿到开箱即用的完整效率包，可关注可选的 **Pro 套装**：

| 能力 | Core（MIT 免费） | Pro 套装（买断） |
| --- | :---: | :---: |
| 任意 HTML 可视化批改器（`editor.html`） | ✅ | ✅ |
| 精准 DOM 定位 + 结构化 AI 审阅包 v2.3 | ✅ | ✅ |
| 修改版实时 DOM 验收 + 运行期 JS 报错捕获 | ✅ | ✅ |
| IndexedDB 多草稿 + 批注状态机 | ✅ | ✅ |
| Mac / Win 双击启动 + 浏览器原生语音输入 | ✅ | ✅ |
| **macOS 零 Python 原生离线 Apple Speech** + **Whisper 离线兜底** | — | ✅ |
| **`editor-ready-html` 单文件打包自测 Skill**（彻底解决多文件导入白屏） | — | ✅ |
| **3 套高颜值交互 HTML 模板**（SaaS 看板 / 移动端 H5 / 企业工作台） | — | ✅ |
| **四大 AI 工具一键安装脚本** + **5 分钟上手指南** + **10 组改稿黄金 Prompt 卡片** | — | ✅ |

> **Pro 套装上架中**（早鸟价 ¥29.9 / $7，原价 ¥49 / $12 一次买断），可先 Star / Watch 仓库获取正式上线通知。

---

## 常用脚本与自测

```bash
# 解析 AI 审阅包、仅筛待修改项并直接提取 sourceHtml
python3 scripts/inspect-prototype.py review_package.json --open-only --extract-html source_work.html

# 运行自动化自测（JS 语法、解析器 E2E、零泄露扫描）
python3 scripts/test_core.py
```

---

## 安全与信任边界

- **100% 本地运行**：不上传任何文件、无遥测、零外部 CDN 依赖；草稿仅保存在本地浏览器 IndexedDB 中。
- **同源 iframe 说明**：为了精确读取 DOM 选择器与滚动偏移，编辑器在 `sandbox="allow-same-origin allow-scripts ..."` iframe 中运行导入页面，请仅导入本地或受信任的 AI 生成 HTML 文件。

## License

[MIT](./LICENSE) © 2026 HTML Review Skill Contributors
