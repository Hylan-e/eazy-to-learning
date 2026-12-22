# Teaching Skill · 智能图文教学

面向「讲懂一个概念」的教学型 Agent Skill：按问题类型选讲解模式与深度，用**文字 + 公式 + 表格 + 图片**穿插的方式讲解，强调**知识准确性**（标准与优化分离、参数与条件明确、五维自检）。

> 适用于 DeepSeek Harness（DSH）的 `~/.agents/skills/` 技能目录；规则本体是纯 Markdown，其他支持 Skill 机制的 AI 平台也可参考。

## 安装（DSH）

```powershell
git clone https://github.com/Hylan-e/eazy-to-learning.git
cd eazy-to-learning
New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.agents\skills" | Out-Null
Copy-Item .\skills\teaching -Destination "$env:USERPROFILE\.agents\skills\" -Recurse -Force
安装后技能目录为 `~/.agents/skills/teaching/SKILL.md`。新会话即可加载。

## 仓库结构

```
skills/teaching/SKILL.md     ← 技能主体（重要）
examples/
  ├─ liquid-pressure-r3/     ← 液体压强教学样本（正文 + Figkit 图 + 审查）
  └─ plc-stepper-r4/         ← PLC 与步进电机控制教学样本
```

每个示例都含 `README.md`（教学正文）、`sources.md`、`run.json`、`review.md`、绘图脚本与 `assets/`。

运行示例绘图脚本：在其所在目录执行 `python make_*.py`，要求当前目录或 `PYTHONPATH` 可导入 `figkit`；图片输出到同目录 `assets/`。

## 技能内容概要

- 讲解模式 / 深度分级、图文穿插排版规范（§3.4）
- 算法图片可追溯性、步骤数与图片数分离（§3.8 / §3.9）
- 知识准确性五维自检（§3.10）：标准与优化、参数准确性、工程条件、技术术语、不确定性
- 配图决策：真实图片 / 算法效果图（真跑）/ 结构化图示 / 示意图
- 输出前自检与反模式清单

## 依赖与其他插件/工具（重要）

**Skill 本体只依赖一个文件：`skills/teaching/SKILL.md`（纯 Markdown），不需要任何其它插件就能用。**
以下都是「有则更好、没有就降级」的可选能力；SKILL.md 里出现这些名字的地方，都标了“可用则用”。

| 组件 | 类型 | 在 Skill 里的用途 | 没装会怎样 |
|---|---|---|---|
| **DSH**（已在 0.3.0-rc.4 测试） | 运行平台 | 加载 `~/.agents/skills/teaching/SKILL.md` | 其他 AI 平台可把 SKILL.md 当 system prompt / 知识文件用 |
| **genui-compare 插件** | DSH 插件（**本仓库未包含**，需另行安装） | 渲染 SKILL §C2 里的 `action-card` 围栏块——它注册 `compare_card` / `step_card` / `knowledge_card` 三种卡 kind，客户端 Body 负责显示 | `action-card` 会变成普通文字块 → 按 Skill 的降级规则，改用 Markdown 表格 / 图 |
| **figkit**（`figkit.py`，工作区里的 Python 绘图库） | Python 库 | SKILL 多处要求用 `figkit.Canvas` 画算法效果图 / 示意图 / 流程图 | 用 Markdown 表格、普通插图，或自己的绘图工具 |
| **figs.diagrams 模板**（flow / sequence / compare，基于 figkit） | 工作区模板 | SKILL §B2 的结构化图示 | 手画或用表格 |
| **URE MCP**（`mcp__ure__ure_search_images` 等） | DSH MCP 服务器 | 搜索真实图片（带验证） | 用别的搜索工具，或自绘 |
| **image_tools MCP**（`mcp__image_tools__*`） | DSH MCP 服务器 | 存图到 `figs/img/`、查看缩略图 | 手动保存 |
| **Python 3 + numpy + Pillow** | 运行时 | 跑算法（真跑效果图） | 无图 / 静态图 |
| 中文字体（`msyh.ttc` 等） | 字体 | figkit 的中文标注 | 换你本机的中文字体；注意部分数学符号会缺字（SKILL §4 已列） |
| 其他（可忽略） | — | `image_search_web`、`web_call` 等是 DSH 的工具名 | 替换成你平台的搜索能力 |

> **本仓库不含** `genui-compare` 插件、`figkit.py`、`figs.diagrams` 的源码——它们是你所在 DSH 工作区/profile 里的独立组件。
> 如果只把 zip 里的 `skills/teaching` 拷到 `~/.agents/skills/`，Skill 就能工作（纯文字 + 表格教学），只是没有 action-card 渲染和 figkit 图。

## 兼容性说明

- 本体规则不绑定模型，任何会读 Markdown 指令的模型均可使用。
- DSH 专有部分（Action Card / GenUI 卡片、`figs.diagrams` 模板、图片搜索 MCP 工具名）在文中已标为「可用则用」；其他平台请按自己的工具替换。
- 文中 `<WORKSPACE>` 为占位符，请替换成你自己的会话工作区路径。

## 示例

- `examples/liquid-pressure-r3/README.md` — 液体压强（公式、表压/绝压、深度、分层、压力与压强）
- `examples/plc-stepper-r4/README.md` — PLC 扫描周期与步进电机脉冲控制

示例图片均为 Figkit 自绘，可随仓库一起分发。

## 许可

- 技能文本：MIT（见 `LICENSE`）
- 示例中的图片：由 Figkit 自绘，同 MIT 许可
- 如你自行加入第三方图片，请保留原作者署名与许可链接（如 CC BY-SA 3.0）

## 致谢

Teaching Skill 及其 R1–R4 回归样本由用户与 AI 助手在 DeepSeek Harness 0.3.0-rc.4 环境下迭代形成。
