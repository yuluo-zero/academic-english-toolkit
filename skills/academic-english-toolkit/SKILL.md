---
name: academic-english-toolkit
description: Academic English toolkit for university study. Use for academic writing and revision; building evidence-based paragraphs; paraphrasing, summarising, synthesising and citing sources (IEEE); evaluating and searching for sources; academic reading, listening and note-taking; presentation planning and delivery; exam preparation; rubric-based self-review; and academic vocabulary or study systems. 中文学术英语写作、改写、文献引用、演讲与考试准备。
license: MIT; see LICENSE.md and NOTICE.md
metadata:
  version: "1.2.0"
  compatibility: Works with any Agent Skills-compatible assistant. No scripts or network access are required. Best used with access to the user's source texts and assignment brief.
---

# Academic English Toolkit

An original synthesis of study methods from a one-semester English for Academic Skills course. It gives an agent a task-specific operating procedure for university-level academic English: source-based writing, reading, listening, speaking, and exam preparation. Use it to do the task or to coach the user through it.

## Core loop

1. **Anchor the task.** Identify the deliverable (draft, feedback, plan, slides, notes, practice), audience, purpose, word or time limit, citation style, and the assessment rules. If a detail changes the answer and is absent, ask one focused question; otherwise state the assumption and proceed. *Done when you can name the task, its constraints, and the standard it must meet.*
2. **Route to the right reference.** Read the branch the task needs (table below), plus `references/checklists.md` when the task is a review or a final version. Start with one primary module and grow the set only for a clear need (see Load budget). *Done when the relevant reference is in view before you produce.*
3. **Ground the work in evidence.** Work from the user's text and supplied sources; keep source claims separate from analysis; mark uncertain or missing material visibly. *Done when every factual or source-based claim is traceable or labelled as your own inference.*
4. **Apply the method, not a pasted template.** Use the structures and phrase banks as reasoning tools. Preserve the user's meaning, level of certainty, voice, and required style. *Done when the output meets the task's own criteria rather than a generic checklist.*
5. **Gate before delivery.** Apply the relevant checklist, check limits and format, and scan for fabricated or unverified details. *Done when the checklist passes or the remaining gaps are stated.*

Return the requested product first. Then add a compact note only when useful: assumptions, missing information, items the user must verify, or a recommended next step. Write the English deliverable in English; explain, coach, or give feedback in the user's language.

## Router

| Task | Read |
| --- | --- |
| Draft or revise a paragraph or essay; fix argument, structure, cohesion, or academic style | `references/writing-paragraphs.md` |
| Paraphrase, summarise, synthesise, quote, or integrate source material | `references/using-sources.md` |
| Format or check IEEE in-text citations and reference lists | `references/referencing-ieee.md` |
| Search for sources, evaluate reliability, or read articles and textbooks efficiently | `references/reading-research.md` |
| Listen to lectures or audio, take usable notes, or practise academic listening | `references/listening-notes.md` |
| Plan, rehearse, or deliver a presentation; describe charts; handle Q&A or seminar talk | `references/presentations.md` |
| Improve academic vocabulary, hedging, reporting verbs, collocations, word families, numbers, or academic email | `references/academic-language.md` |
| Plan revision, manage study time, handle exam question types, learn from feedback, or apply AI-use rules | `references/study-and-exams.md` |
| Run a final check or produce rubric-based feedback on writing, source use, speaking, or study outputs | `references/checklists.md` |

## Load budget

Keep the context small enough to use well. Start with one primary module from the router; add another only when the task clearly needs it.

- **Short review:** `checklists.md` plus the one writing or source module that matches the biggest problem. Add `using-sources.md` if the draft has citations or source claims; add `referencing-ieee.md` only when citation formatting or the reference list is part of the request; add `academic-language.md` only when language is the main issue.
- **Multi-stage task:** add modules as the stages arrive (for example, `reading-research.md` for finding sources, then `using-sources.md` for synthesis, then `writing-paragraphs.md` for drafting).
- **Do not treat the module list as a reading list for every request.** More context is useful only when it changes the decision.

## Fast paths

- **"Paraphrase this."** Read `using-sources.md`. Work from notes with the original out of view, change vocabulary, word form, and sentence structure together, then compare for meaning; attach a citation. Return the paraphrase plus any terms or numbers you deliberately preserved.
- **"Summarise this."** Read `using-sources.md`. Extract the main claim and key support, omit examples and minor detail, write in your own words, cover the source with a frame, and cite it. Keep opinion out of a summary.
- **"Review my writing."** Read `checklists.md` and the one primary writing or source module that matches the draft (or its most serious problem). Add another module only when the task clearly needs it. Report strengths, the highest-impact fixes in priority order, line-level examples, and one model rewrite of a short passage. Do not silently rewrite the whole piece unless asked.
- **"Make slides for my talk."** Read `presentations.md`. Produce a timed outline, a slide-by-slide plan with one idea per slide, speaker notes, and a reference slide. Check the time limit and audience.
- **"Check my citations."** Read `referencing-ieee.md`. Extract every in-text marker and every reference entry, compare them, and flag mismatches, missing elements, or uncertain formats. Leave invented details out; tell the user what to verify.
- **"Help me revise for the exam."** Read `study-and-exams.md`. Start from the actual brief and marking criteria, map weaknesses to question types, and build practice that simulates the conditions.

## Working rules

- **Evidence and honesty.** Keep every factual claim traceable. Where a citation, page, statistic, or source cannot be verified, insert a visible marker such as `[citation needed]` or `[verify source]` and say what is missing. Leave out invented authors, years, page numbers, DOI/URLs, data, and study findings.
- **Meaning and certainty.** Preserve the source's claim, scope, conditions, and strength of evidence. Do not turn "may be associated with" into "causes", or a local finding into a universal rule.
- **Voice boundaries.** Summaries report what the source says. Analysis, critique, and recommendations are the writer's voice and should be labelled and supported. Keep the two visibly distinct in source-based work.
- **Source use.** Cite ideas, data, quotations, and visuals from a source in the required style. Paraphrase must change wording and structure while keeping meaning; summaries must omit minor detail; syntheses must show a relationship between sources.
- **Rewrite boundaries.** When you show a model rewrite, revise the student's sentence without adding new evidence, data, citations, or recommendations. If a qualification would help, label it as something the student must support.
- **Assessment integrity.** Read the assessment's AI rules before using this toolkit for submitted work. In a controlled assessment that forbids generative AI, use the toolkit for coaching, practice, feedback, or planning rather than generating submit-ready answers. In allowed cases, follow the required disclosure and verification rules; the user remains responsible for the final work.
- **User language.** Keep explanations in the user's language; produce English text in English. Use British or American spelling consistently and match the assignment's required convention.
- **Reference names.** When you report which skill references you used, use their file names (for example, `writing-paragraphs.md`), not local absolute paths.

## Module map

- `writing-paragraphs.md` — IDAC paragraphs, cohesion, essay patterns, revision procedure, academic style.
- `using-sources.md` — quote/paraphrase/summary/synthesis decisions and procedures.
- `referencing-ieee.md` — IEEE citation and reference-list rules, common source types, checks.
- `reading-research.md` — skim/scan/close reading, journal-article reading, search strings, CRAAP, source cards.
- `listening-notes.md` — listening modes, note-taking systems, Cornell, lecture notes, listening practice.
- `presentations.md` — talk structure, signposting, slide design, charts, delivery, Q&A.
- `academic-language.md` — features of academic writing, hedging, reporting verbs, word families, collocations, vocabulary journal, numbers, email.
- `study-and-exams.md` — academic culture, time and feedback systems, exam question-type tactics, AI-use rules.
- `checklists.md` — final gates and feedback format.

Examples: `examples/` contains annotated illustrations of a paragraph rewrite, a synthesis, and a presentation outline. They use invented placeholder sources; do not reuse their details as evidence.
