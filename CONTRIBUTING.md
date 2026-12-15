# Contributing

Thanks for considering a contribution. This repository is a small, self-contained Agent Skill; clarity and correctness matter more than volume.

## Before opening a pull request

1. Run the validator from the repository root:

   ```bash
   python scripts/validate_skill.py
   ```

2. Check that the package still contains **no course materials** and **no personal data**: no student names, IDs, emails, credentials, local absolute paths, or assessment papers.
3. Keep examples synthetic. If you add a citation, use a clearly marked placeholder; do not invent a real-looking source.
4. If you change a method described in a course, make the change generic enough for other university contexts. Do not add institution-specific exam rules or marking-scheme text.
5. Update `README.md` and `README.zh-CN.md` if the structure or installation changes.

## Writing style

- Task-oriented: say what to do, in what order, and how to know it is done.
- British English spelling, consistent with the existing files.
- Prefer concrete procedures, short checklists, and phrase banks over general advice.
- Keep `SKILL.md` a router. Put branch-specific detail in `references/`.
- Do not duplicate a meaning in several files; point to the canonical reference instead.

## Scope

Good contributions include:

- a worked example with a synthetic source;
- a clearer procedure or completion criterion;
- a correction to a referencing rule (with the official guide cited in the PR);
- an evaluation prompt that exposes a failure mode of the skill;
- installation support for another Agent Skills client.

Out of scope: generating submit-ready answers for controlled assessments, adding copyrighted course content, and adding telemetry or network calls to the skill.

## License

By contributing, you agree that your contribution is released under the MIT License in `LICENSE`.
