# Changelog

## 1.2.0 — 2026-12-15

- Added a load-budget rule so short reviews start with a small reference set.
- Added evaluation case 11 for model-rewrite boundaries and a process check for reference load.
- Clarified that reports of used references should use file names rather than local absolute paths.
- Added `scripts/build_zip.py` for deterministic, cross-platform zip builds.
- Added GitHub Actions CI for validation, zip-content consistency, and a project-local install test, using current Node 24-compatible action versions.
- Recorded a follow-up smoke test showing the reference-load change (five modules to three).
- Documented and verified `skills` CLI discovery/installation.
- Bumped the skill metadata version to 1.2.0.

## 1.1.0 — 2026-12-15

- Added an evaluation protocol, ten behaviour cases, and a before/after smoke-test demo under `evals/`.
- Tightened the model-rewrite rule: rewrites stay within the student's evidence and claims.
- Bumped the skill metadata version to 1.1.0.

## 1.0.0 — 2026-12-15

- Initial public release.
- Added the portable `academic-english-toolkit` Agent Skill with nine reference modules.
- Added annotated examples for paragraph rewriting, synthesis, and presentation planning.
- Added install scripts for DSH, Claude Code, and project-local installations.
- Added a structure validator.
- Added MIT license, notice, and bilingual README files.
