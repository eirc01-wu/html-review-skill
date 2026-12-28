# HTML Review Skill

让 AI 原型审阅从“打字改稿 AI 总改错”变成“圈点定位 + 结构化 DOM 审阅包”。HTML Review Studio 是一个零外部 CDN 依赖的本地可视化批改器。它记录路由、元素选择器、坐标和状态，帮助 Claude Code、OpenAI Codex、Cursor、Antigravity、OpenCode 精确修改，并在修改版中实时验收 DOM。

## 核心特性
- 单文件 HTML 原样运行，支持 Hash 路由与交互
- 定位、箭头、框选、整体备注和多轮批注状态
- AI 审阅包 v2，`schemaVersion: 2.3`，含 SHA-256、目标 DOM、`uid` 与 `open/resolved/wont_fix`
- Apple Speech / Whisper 本地服务优先，未启动时自动切换浏览器 Web Speech API（zh-CN）
- 原版与修改版对比，运行期 JS 错误与目标元素变化检查
- MIT 开源，Windows 与 macOS 双击即可启动

## 30 秒开始
```bash
scripts/serve.sh --open
```
也可双击 `start-mac.command`，Windows 双击 `start-win.bat`。打开编辑器后导入 `examples/saas-dashboard-v1.html`，圈选元素并导出 AI 审阅包，再让你的 AI Coding Agent 应用批注，导入 v2 验收。

Agent 安装指引：将本仓库放入项目技能目录，或在 Claude Code / Codex / Cursor / Antigravity / OpenCode 中提供 `SKILL.md` 与仓库路径。

## Core 与 Pro
| 能力 | Core 免费 MIT | Pro 套装 |
|---|---|---|
| 可视化批注与 AI 审阅包 v2.3 | ✓ | ✓ |
| 浏览器 Web Speech 兜底 | ✓ | ✓ |
| 本地 Apple Speech / Whisper 集成 | ✓ | ✓ |
| 商业模板、团队同步与优先支持 | — | ✓ |
| 价格 | $0 | 早鸟 ¥29.9 / $7 买断 |

购买链接预留：<!-- PRO_LINK_CN -->  <!-- PRO_LINK_GLOBAL -->

## License
MIT License，版权归 HTML Review Skill Contributors。
