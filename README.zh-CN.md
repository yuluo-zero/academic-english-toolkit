# Academic English Toolkit（学术英语工具箱）

[github.com/yuluo-zero/academic-english-toolkit](https://github.com/yuluo-zero/academic-english-toolkit) · [最新 Release](https://github.com/yuluo-zero/academic-english-toolkit/releases/latest) · ![Validate](https://github.com/yuluo-zero/academic-english-toolkit/actions/workflows/validate.yml/badge.svg)

把一门大学学术英语课里真正有用的方法，整理成一个**可移植的 Agent Skill**：既能给当前 AI 用，也能安装到支持 `SKILL.md` 的其他 AI Agent 里，适合单独开源。

它不是课程资料合集，也不包含课件、学生作业或考试原文。方法是从课程材料里重新提炼、用原创文字重写的，配套示例全部使用占位引用，不能当成真实文献使用。

## 里面有什么

核心是一个可安装目录 `skills/academic-english-toolkit/`：

```text
skills/academic-english-toolkit/
├── SKILL.md                       # 路由、核心流程、工作规则
├── references/
│   ├── writing-paragraphs.md      # IDAC 段落、衔接、文章结构
│   ├── using-sources.md           # 引用、改写、摘要、综合
│   ├── referencing-ieee.md        # IEEE 文内引用与参考文献
│   ├── reading-research.md        # 略读/扫读/精读、检索、CRAAP 评估
│   ├── listening-notes.md         # 听力、Cornell 笔记、缩写
│   ├── presentations.md           # 演讲结构、图表、表达、问答
│   ├── academic-language.md       # hedging、转述动词、词汇、邮件
│   ├── study-and-exams.md         # 学习系统、考试题型、AI 使用规则
│   └── checklists.md              # 交付前检查清单与反馈格式
├── examples/                      # 段落改写、综合、演讲提纲三个示例
├── LICENSE.md
└── NOTICE.md
```

课程里比较有代表性的东西包括：

- **IDAC 段落模型**：Introduce → Describe → Analyse → Conclude，把“引用来源”和“自己的分析”分开；
- **盲改写（blind paraphrase）**：理解原文 → 用笔记转写 → 离开原文写 → 回查意义与措辞；
- **摘要漏斗**：来源框定 → 核心要点 → 总结句；
- **综合矩阵**：按主题而不是按作者整理多篇文献，再写出“同意/分歧/互补”；
- **CRAAP 来源评估**与检索式构造；
- **Cornell 笔记**、听力三遍法；
- **演讲结构 + signposting + 图表描述 + Q&A 三步法**；
- **评分标准导向前置检查**，以及 AI 使用边界。

## 适用场景

- 学术英语写作课、EAP 课程、理工科英文作业；
- 需要改写、摘要、文献综述、引用整合的课程作业；
- 雅思/托福/高校英语阅读与听力备考；
- 课堂汇报、TED-style talk、小组讨论；
- 听完英文讲座后整理笔记、复习；
- 学术词汇、搭配、词族、学术邮件；
- 让 AI 当“写作教练”，按 rubric 给出可执行的修改建议。

**不适合：** 代替你读原文、伪造文献或数据、绕过学校对受控考核的 AI 规定、代替查重工具。

## 安装

克隆仓库：

```bash
git clone https://github.com/yuluo-zero/academic-english-toolkit.git
cd academic-english-toolkit
```

这个包遵循开放的 `SKILL.md` 结构（Agent Skills 约定）。基本动作就是把 `skills/academic-english-toolkit` 这个文件夹放进对应 Agent 的技能目录。

如果用 [`skills` CLI](https://github.com/vercel-labs/skills)，它可以直接发现并安装这个仓库：

```bash
npx skills add yuluo-zero/academic-english-toolkit --skill academic-english-toolkit
```

CLI 在交互模式下会询问安装范围和目标客户端。Claude Code 的脚本化示例：

```bash
npx skills add yuluo-zero/academic-english-toolkit --skill academic-english-toolkit --project --agent claude-code --copy
```

### 用脚本安装

在仓库根目录运行（Windows PowerShell）：

```powershell
# 装进 DeepSeek Harness 当前用户
.\scripts\install.ps1 -Agent dsh -Scope user

# 装进 Claude Code 当前用户
.\scripts\install.ps1 -Agent claude -Scope user

# 装成项目级，供 Codex / Cursor / Gemini CLI 等读取
.\scripts\install.ps1 -Agent project -Scope project -ProjectRoot .
```

macOS / Linux：

```bash
./scripts/install.sh dsh user
./scripts/install.sh claude user
./scripts/install.sh project project .
```

如果 Windows PowerShell 因执行策略拦截本地脚本，可以用一次性的绕过方式运行：

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\install.ps1 -Agent dsh -Scope user
```

### 手动安装

| 客户端 | 用户级目录 | 项目级目录 |
| --- | --- | --- |
| DeepSeek Harness (DSH) | `~/.dsh/skills/academic-english-toolkit/` | `.dsh/skills/academic-english-toolkit/` |
| Claude Code | `~/.claude/skills/academic-english-toolkit/` | `.claude/skills/academic-english-toolkit/` |
| Codex | `~/.agents/skills/academic-english-toolkit/` | `.agents/skills/academic-english-toolkit/` |
| Cursor | `~/.cursor/skills/` 或 `~/.agents/skills/` | `.agents/skills/` 或 `.cursor/skills/` |
| Gemini CLI | `~/.gemini/skills/` 或 `~/.agents/skills/` | `.agents/skills/` 或 `.gemini/skills/` |

不同客户端发现技能的路径会变，安装前最好看一下它当前的 skill 文档。项目级 `.agents/skills/` 是较通用的可移植位置；Claude Code 不会扫描 `.agents/skills/`，所以 Claude 要放 `.claude/skills/`。

`dist/academic-english-toolkit.zip` 是技能文件夹的压缩包，`SKILL.md` 在压缩包根目录。支持“上传技能 zip”的产品可以直接导入；也可以解压到上面的目录。

### 不支持 SKILL 的 Agent

1. 把 `SKILL.md` 贴进它的自定义指令或项目指令；
2. 需要哪类任务，就把 `references/` 下对应的文件一起给它；
3. 用下面的提示词调用。

## 怎么用

技能是模型可自动选择的；也可以直接点名。

```text
Use academic-english-toolkit to review my summary. Here is the task, the source text, and the marking criteria: ...
```

```text
Use academic-english-toolkit to paraphrase this paragraph for an academic essay. Preserve the meaning and give me the citation placeholder.
```

```text
Use academic-english-toolkit to check my IEEE reference list and in-text citations.
```

```text
Use academic-english-toolkit to turn my research notes into a 5-minute presentation plan with speaker notes and a reference slide.
```

它会先区分任务类型，只加载需要的参考文件；如果是审稿式反馈，会按“结论 → 最值得改的三处 → 行级例子 → 一段示范改写 → 下一步”给出，而不是直接整篇重写。

## 设计原则

- **路由，而不是一段巨型提示词。** `SKILL.md` 只负责判断任务和指路，细节按需加载。
- **流程 + 完成标准。** 每个流程都有“做到什么算完成”的检查点，最后再用检查清单兜底。
- **来源诚实。** 要求把“文献说了什么”和“我认为什么”分开；无法核实的引用、年份、页码、数据，用 `[citation needed]` 标出，不能编。
- **考核诚信。** 区分“教练模式”和“直接产出可提交答案”；受控考核禁止 AI 时，只做练习、反馈和讲解。
- **原创文本。** 方法论来自课程，但表达、例子和组织方式是重新写的。

## 开源与版权注意

- 这个仓库**不包含**课程原始文件；只保留重新组织后的方法。
- 课程材料、评分标准、学生作业、讲义等原始内容如果有版权，仍归原权利人；开源前不要把它们放进仓库。
- 示例中的 `[1]`、`[2]` 等是占位引用，不是真实文献；可以在 README 和示例顶部保留这个提示。
- CRAAP、Cornell、SQ3R、IEEE、Pomodoro 等是公开方法/标准，名称归各自权利人；在 NOTICE 里说明“不使用其名义、无背书”比较稳妥。
- 开源许可证为 MIT（见 `LICENSE`），只覆盖本仓库原创文本。若之后加入第三方内容，需单独说明。
- 如果要把这个技能发到公开仓库，建议保留 `NOTICE.md`、`LICENSE`，并在发布说明中写清“不是官方课程材料，不代表学校或课程团队”。

## 评测

`evals/` 里包含行为评测协议、11 个案例（段落审稿、改写、摘要、综合、引用检查、CRAAP、演讲、考试准备、受控考核的诚信边界、缺少来源信息、改写边界）和一个前后对比 demo。它是行为检查，不是 benchmark。详见 [`evals/README.md`](evals/README.md)。

## 验证状态

- 结构、frontmatter 与内部链接由仓库中的校验脚本检查；改动后可运行 `python scripts/validate_skill.py`。
- 分发的 zip 用 `python scripts/build_zip.py` 重建；发布前会与技能目录逐文件比对。
- GitHub Actions 会在 push 和 pull request 时运行校验、检查 zip 内容是否与技能目录一致，并测试项目级安装。
- 开发时已在 DeepSeek Harness 中作为用户级技能安装并加载。
- 验证时用 `skills` CLI 成功发现并安装到 Claude Code 项目目标（copy 模式）。
- 其他客户端的行为取决于其当前版本对 Agent Skills 的加载方式，安装后建议用一个真实任务测试。
- 示例为教学过程示意，引用均为占位，不构成事实依据。
- 评测案例和前后对比 demo 是行为检查，不是严格 benchmark，也不能据此宣称考试成绩提升。

## 目录结构

```text
academic-english-toolkit/
├── .github/workflows/validate.yml
├── README.md
├── README.zh-CN.md
├── LICENSE
├── NOTICE.md
├── CONTRIBUTING.md
├── CHANGELOG.md
├── evals/
│   ├── README.md
│   ├── cases.md
│   └── demo.md
├── skills/
│   └── academic-english-toolkit/
├── scripts/
│   ├── build_zip.py
│   ├── check_zip.py
│   ├── install.ps1
│   ├── install.sh
│   └── validate_skill.py
└── dist/
    └── academic-english-toolkit.zip
```

## 许可

原创文本采用 MIT License（见 `LICENSE`）。第三方名称、框架与标准仍受其各自条款约束，详见 `NOTICE.md`。
