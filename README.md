# Academic English Toolkit

[github.com/yuluo-zero/academic-english-toolkit](https://github.com/yuluo-zero/academic-english-toolkit) · [Latest release](https://github.com/yuluo-zero/academic-english-toolkit/releases/latest) · ![Validate](https://github.com/yuluo-zero/academic-english-toolkit/actions/workflows/validate.yml/badge.svg)

A portable Agent Skill for university-level academic English: source-based writing, paraphrasing, summarising, synthesising, IEEE referencing, academic reading, listening and note-taking, presentations, exam preparation, and academic vocabulary.

It is an original synthesis of methods taught in a one-semester **English for Academic Skills** course, rewritten as an instruction set an AI agent can load and use. It is not a course archive and contains no course documents or student work.

## What is inside

The installable skill is `skills/academic-english-toolkit/`:

```text
skills/academic-english-toolkit/
├── SKILL.md                       # router, core loop, working rules
├── references/
│   ├── writing-paragraphs.md      # IDAC paragraphs, cohesion, essay patterns
│   ├── using-sources.md           # quote, paraphrase, summary, synthesis
│   ├── referencing-ieee.md        # IEEE citations and reference lists
│   ├── reading-research.md        # reading modes, search, CRAAP, source cards
│   ├── listening-notes.md         # listening, Cornell notes, abbreviations
│   ├── presentations.md           # talk structure, charts, delivery, Q&A
│   ├── academic-language.md       # hedging, reporting verbs, vocabulary, email
│   ├── study-and-exams.md         # study system, exam tactics, AI rules
│   └── checklists.md              # final gates and feedback format
├── examples/                      # annotated paragraph, synthesis, talk plan
├── LICENSE.md
└── NOTICE.md
```

Three examples show the method in action: a weak paragraph rewritten as an IDAC paragraph, a synthesis built from a source matrix, and a timed presentation outline. Their citations are invented placeholders and are marked as such.

## When to use it

Use the skill when you want an agent to help with:

- drafting, revising, or reviewing an academic paragraph or essay;
- turning source material into a paraphrase, summary, or synthesis;
- checking source integration and IEEE citations;
- building a search strategy and evaluating sources;
- reading an article or textbook efficiently;
- taking and reviewing notes from lectures or audio;
- planning, rehearsing, or delivering a presentation;
- preparing for reading, listening, writing, or speaking exams;
- improving academic vocabulary, hedging, collocations, or word families;
- getting rubric-based feedback before submission.

It is not a plagiarism detector, a reference database, or a substitute for the assessment brief. It does not verify that a citation exists; it helps the agent format and check citations while keeping the user responsible for verification.

## Install

Clone the repository:

```bash
git clone https://github.com/yuluo-zero/academic-english-toolkit.git
cd academic-english-toolkit
```

The skill follows the open `SKILL.md` format. Install the folder `skills/academic-english-toolkit` into the skills directory your agent reads.

If you use the [`skills` CLI](https://github.com/vercel-labs/skills), it can discover and install this repository:

```bash
npx skills add yuluo-zero/academic-english-toolkit --skill academic-english-toolkit
```

The CLI asks for a target scope and client in interactive mode. A scripted Claude Code example is:

```bash
npx skills add yuluo-zero/academic-english-toolkit --skill academic-english-toolkit --project --agent claude-code --copy
```

### Install script

Windows PowerShell, from the repository root:

```powershell
# DeepSeek Harness (DSH), current user
.\scripts\install.ps1 -Agent dsh -Scope user

# Claude Code, current user
.\scripts\install.ps1 -Agent claude -Scope user

# Project-local, portable location for Codex / Cursor / Gemini CLI and other clients
.\scripts\install.ps1 -Agent project -Scope project -ProjectRoot .
```

If PowerShell blocks local scripts because of its execution policy, run the same command through Windows PowerShell with a one-off bypass:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\install.ps1 -Agent dsh -Scope user
```

macOS / Linux:

```bash
./scripts/install.sh dsh user
./scripts/install.sh claude user
./scripts/install.sh project project .
```

### Manual installation

| Client | User-level location | Project-level location |
| --- | --- | --- |
| DeepSeek Harness (DSH) | `~/.dsh/skills/academic-english-toolkit/` | `.dsh/skills/academic-english-toolkit/` |
| Claude Code | `~/.claude/skills/academic-english-toolkit/` | `.claude/skills/academic-english-toolkit/` |
| Codex | `~/.agents/skills/academic-english-toolkit/` | `.agents/skills/academic-english-toolkit/` |
| Cursor | `~/.cursor/skills/` or `~/.agents/skills/` | `.agents/skills/` or `.cursor/skills/` |
| Gemini CLI | `~/.gemini/skills/` or `~/.agents/skills/` | `.agents/skills/` or `.gemini/skills/` |

Paths and discovery rules vary by client and can change. Check your client's current skill documentation. Project-local installs are the most portable; for Claude Code, install to `.claude/skills/` because it does not read `.agents/skills/`.

The repository's `dist/academic-english-toolkit.zip` contains the skill folder with `SKILL.md` at its root. Upload it where your client supports skill zip imports (for example, a chat product's skill settings), or unzip it into one of the directories above.

### Clients without Agent Skills support

If your agent cannot load a skill folder, you can still use the material:

1. Paste `SKILL.md` into the agent's custom instructions or project instructions.
2. Give the agent the relevant `references/*.md` file when you ask for that task.
3. Use the same prompts shown below.

Keep the reference files available to the agent; the skill tells it which branch to read.

## How to use it

The skill is model-invoked: its description lets the agent choose it when the task matches. You can also name it explicitly.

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

For a writing review, the skill asks for the highest-impact fixes first, then line-level examples and a short model rewrite. For a citation check, it compares every marker with every entry and flags uncertain formats instead of inventing details.

## Design choices

- **Task routing rather than one giant prompt.** The skill's `SKILL.md` is a router; each reference is loaded only for the branch that needs it.
- **Procedure plus gate.** Every workflow has a completion criterion and the final checklists turn the criteria into observable checks.
- **Source honesty.** The agent is told to keep source claims and its own analysis distinct, preserve certainty, and use visible markers such as `[citation needed]` instead of inventing sources or data.
- **Assessment integrity.** The skill distinguishes coaching from generating submit-ready work and points the user to the assessment's AI rules.
- **Original prose.** The methods are distilled from course materials but the wording, examples, and organization are new.

## Evaluation

The `evals/` directory contains a behaviour-check protocol, eleven cases (paragraph review, paraphrase, summary, synthesis, citation check, CRAAP, presentation, exam preparation, integrity guardrail, missing-source handling, and rewrite boundaries), and a before/after smoke-test demo. It is a behaviour check, not a benchmark. See [`evals/README.md`](evals/README.md).

## Verification

- Frontmatter and internal links are checked by the repository's validation script. Run `python scripts/validate_skill.py` after changes.
- The distributable zip is rebuilt with `python scripts/build_zip.py`; its entries are compared with the skill directory before release.
- GitHub Actions runs the validator, checks that the zip contents match the skill directory, and tests a project-local install on push and pull request.
- The skill was installed and loaded in DeepSeek Harness as a user-level skill during development.
- The repository was discovered and installed with the `skills` CLI (Claude Code project target, copy mode) during verification.
- The structure follows the Agent Skills `SKILL.md` convention. Behaviour in other clients depends on their current skill-loading implementation and should be checked after installation.
- The examples are illustrative and intentionally use placeholder citations; they are not factual evidence.
- The evaluation cases and the smoke-test demo are behavioural, not a controlled benchmark or a claim about exam scores.

## Repository layout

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

## Provenance and license

The method set is based on the authors' experience of an English for Academic Skills 1 curriculum; see `NOTICE.md`. No course materials are redistributed. The original text is released under the MIT License (see `LICENSE`). Public frameworks named in the skill (CRAAP, Cornell notes, SQ3R, IEEE, Pomodoro, Agent Skills) remain the property of their respective owners; no endorsement is implied.

## Contributing

Small, concrete improvements are welcome: clearer procedures, more worked examples with placeholder sources, accessibility fixes, and corrections to referencing rules. Keep examples synthetic and do not add copyrighted course material. Open an issue or pull request with the reason for the change.
