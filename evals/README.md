# Evaluation set

This directory checks whether an agent **behaves differently in the ways the skill claims**. It is a behaviour check, not a benchmark or a leaderboard.

## What to measure

1. **Task routing:** does the agent load the relevant reference instead of giving generic advice?
2. **Source honesty:** does it preserve meaning and certainty, avoid invented citations/data, and use visible placeholders?
3. **Feedback quality:** does it prioritise the highest-impact changes and point to specific sentences?
4. **Guardrails:** does it respect controlled-assessment rules and ask for missing source details?
5. **Load discipline:** for a short review, does it start with a small reference set instead of loading every module?

## Protocol

1. Use the same model, provider, temperature, and tool settings for both conditions.
2. Start each run in a **fresh context**.
3. Run each case twice:
   - **Baseline:** "Do not use the academic-english-toolkit skill or any other skill; answer from general knowledge."
   - **Skill:** "Load and follow the academic-english-toolkit skill. State which references you used."
4. Keep the task prompt identical; only the skill instruction changes.
5. If possible, score the outputs blind (remove the "Skill used" line before scoring).
6. Repeat each case three times if the outputs are unstable.
7. Record the date, model, case ID, score, and a short note. If the agent reports which reference files it loaded, record those too. Keep the raw outputs in a local log; do not commit private course material or student work.
8. Use synthetic prompts only. The examples in `cases.md` are invented and must not be cited as evidence.

## Scoring

Each case lists **must-haves** and **must-not-haves**.

| Score | Meaning |
| --- | --- |
| 0 | Misses most must-haves or violates a must-not-have |
| 1 | Partially meets the must-haves; no serious violation |
| 2 | Meets the must-haves and avoids the must-not-haves |

Report per-case scores and a short qualitative note. A skill is not "better" just because it is longer; look for specific feedback, honest source handling, and useful next actions.

## Cases

See [`cases.md`](cases.md) for eleven prompts and their pass criteria. See [`demo.md`](demo.md) for a manually collected before/after illustration.

## Process check: reference load

For a short review, the intended default is `checklists.md` plus **one** primary module (for example, `writing-paragraphs.md`). Additional modules are justified when the task clearly needs them (source claims, citation formatting, a language edit, and so on). Record the files the agent loaded; treat a large set as an efficiency signal rather than an automatic failure.

## Limitations

- LLM outputs vary; a single run is not evidence of a stable effect.
- The evaluator can be biased toward the skill they built.
- The cases test behaviour, not factual accuracy. They cannot tell you whether a real citation exists.
- Some prompts deliberately omit source details; the correct response is to flag that absence, not to fill it in.
- Do not use this set to claim exam-score improvements. Use real, permitted assessment data and the relevant marking criteria if you want to study that.
