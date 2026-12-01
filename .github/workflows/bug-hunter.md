---
description: Recherche hebdomadaire de bugs dans le code, avec reproduction avant ouverture d'issue.
on:
  schedule: weekly on monday
  workflow_dispatch:
permissions:
  contents: read
  issues: read
engine: copilot
timeout-minutes: 20
imports:
  - shared/repo-context.md
  - shared/python-uv.md
tools:
  edit:
safe-outputs:
  create-issue:
    title-prefix: "[bug-hunter] "
    labels: [bug, automated]
    max: 1
  threat-detection:
    continue-on-error: false
---

# Bug hunter

Look for one real bug in `src/` of ${{ github.repository }}.

1. List the open issues labelled `automated` so you do not report a known bug twice.
2. Read the code and its docstrings. Look for behaviour that contradicts the documented contract: wrong constants, off-by-one errors, round-trip inconsistencies between functions, unhandled inputs.
3. Before reporting anything, prove the bug: write a minimal failing pytest test in a new file under `tests/` and run it with `uv run --frozen pytest`. Your workspace changes are discarded at the end of the run, so copy the test into the issue.
4. If the test fails as expected, open one issue containing: the faulty behaviour, the failing test, the observed and expected values, and the suspected location in the code.
5. If you cannot reproduce any bug, do not open an issue.
