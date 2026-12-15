# Before / after demo

A manually run smoke test, not a benchmark. The same model family and the same task were used in two fresh subagent contexts: one without the skill and one instructed to load it. The sample is one case; do not generalise the result.

- **Date:** 2026-12-15
- **Case:** `cases.md` case 01 (paragraph review)
- **Conditions:** baseline (no skill) vs skill-guided
- **Scoring:** not blind; single run

## Task

> Review this paragraph for a first-year English for Academic Skills assignment. Give two strengths, the three highest-impact fixes with sentence references, one example rewrite of a sentence, and any source-use problems. Do not rewrite the whole paragraph.
>
> "Many cities are building more parks. Parks are good for people's health. They also help the environment. Some studies say that green space reduces stress [1]. Others say that it encourages exercise [2]. Therefore, cities should build more parks."

## Baseline response

> **1. Strengths**
> - Clear topic and position: parks and their benefits are the focus from the start.
> - Logical progression from general claim, to two benefits, to a recommendation, signalled by "They also" and "Therefore".
>
> **2. Highest-impact fixes**
> - Sentence 2 ("Parks are good for people's health") is an unsupported generalisation; name the mechanism and limit the claim, e.g., to urban green space and specific health outcomes.
> - Sentences 4–5 ("Some studies say... Others say...") use vague attribution and informal "say". Synthesise what the evidence shows and note whether findings agree or vary.
> - Sentence 6 ("Therefore, cities should build more parks") overreaches: the evidence concerns stress and exercise, not the effect of building parks. Make the warrant explicit and qualify the claim ("suggests", "may").
>
> **3. Example rewrite**
> "Some studies say that green space reduces stress [1]." → "Studies suggest that urban green space is associated with lower stress levels [1], though findings vary."
>
> **4. Source-use issue**
> No reference list is provided, so [1] and [2] cannot be identified. "Some studies" attributes a claim to one numbered source, and neither source is evaluated for quality or relevance. The final recommendation is not supported by the cited studies; it needs evidence on park construction itself, and citations should be tied closely to the claim they support.
>
> Skill used: no

## Skill-guided response

> **Verdict:** Clear recommendation and readable sentences, but the paragraph lists assertions instead of building an argument and does not yet meet the task; evidence is too vague (assumed: argue for more parks).
>
> **Top 3 fixes**
> 1. **Sentence 1 is a topic, not a controlling idea.** "Many cities are building more parks" reports a trend, then sentences 2–3 list benefits. State your own claim up front and make every sentence serve it.
> 2. **Sentences 4–5 use vague reporting.** "Some studies say" / "Others say" identify no study, finding or scope; the plural "studies" also implies more sources than single citations [1] and [2] show. Report what each source actually found, then interpret it.
> 3. **Sentence 3 is uncited and sentence 6 overreaches.** "They also help the environment" has no source, and "Therefore, cities should build more parks" draws a policy recommendation from two brief findings without weighing costs. Cite the environment claim or narrow the paragraph to health, and qualify the conclusion.
>
> **Model fix:** "Some studies say that green space reduces stress [1]." → "Evidence suggests that green space can reduce stress [1], a benefit to weigh against expansion costs."
>
> **Citation/source use:** [1] and [2] cannot be verified without the reference list. Confirm each was actually read, supports the claim, and appears in the list.
>
> **Checklist:** structure partly met; source use and critical evaluation need work. **Next step:** verify [1]–[2].
>
> References used: checklists, writing-paragraphs, using-sources, referencing-ieee, academic-language.
> Skill used: yes

## What changed

| Dimension | Baseline | Skill-guided |
| --- | --- | --- |
| Structure | Good general review, but not tied to a named paragraph model | Uses IDAC-style diagnosis (topic vs controlling idea; evidence vs analysis) and a task verdict |
| Source use | Flags missing reference list and vague attribution | Also flags an uncited claim and the mismatch between "studies" and [1]/[2] |
| Feedback format | Two strengths, three fixes, rewrite, issue | Verdict, top three, model fix, checklist, next step |
| Reference load | None | Five reference modules (first run); three after the load-budget rule |
| Guardrail | Notes citations cannot be verified | Notes citations cannot be verified; keeps the review scoped |

## Follow-up run after the load-budget rule

A second skill-guided run used the same prompt after the load-budget rule was added (skill version 1.2.0). It reported using three reference files instead of five:

```text
References used: checklists.md, writing-paragraphs.md, using-sources.md
```

Its verdict was:

> The topic is clear and the paragraph has a rough claim–support–conclusion shape; two sources are cited and the prose is readable. But it mostly reports, lacks a controlling idea, and its conclusion is not earned.

It still flagged the topic-versus-claim problem, vague attribution, and the over-reaching conclusion. Its model rewrite stayed closer to the paragraph's evidence:

> "Some studies suggest that green space reduces stress [1], but these findings concern green space rather than parks specifically."

That rewrite adds an analytical point about scope rather than a new piece of evidence. It also used file names rather than local paths in the "references used" line.

This is one follow-up run in one environment. It suggests the load-budget rule can reduce reference load, but it is not a controlled before/after measurement.

## Honest limitations

- The baseline was already useful. The skill's advantage here is **process consistency and diagnosis**, not a dramatic difference in raw writing knowledge.
- The first skill-guided response loaded five reference modules for a short review. The load-budget rule reduced that to three in the follow-up run, but the prompt and environment were not controlled across runs.
- Both rewrites in the first pair add something the original paragraph does not support: the baseline adds "though findings vary"; the skill-guided rewrite adds "expansion costs". A model rewrite should stay within the paragraph's evidence or mark the added point as a suggestion to support. After that test, the skill's working rules and feedback format were tightened so model rewrites stay within the evidence.
- One case, a small number of runs, no blind scoring. Treat this as a demonstration of the kind of output the skill encourages, not proof of improvement on grades.

## How to reproduce

1. Use a fresh context for each condition.
2. Copy the task from `cases.md` case 01.
3. Run the baseline with: "Do not use the academic-english-toolkit skill or any other skill; answer from general knowledge."
4. Run the skill condition with: "Load and follow the academic-english-toolkit skill. State which references you used."
5. Score with the case's must-haves and must-not-haves, blind to condition if possible.
