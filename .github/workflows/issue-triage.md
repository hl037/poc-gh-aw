---
description: Tri des nouvelles issues (labels et commentaire de qualification).
on:
  issues:
    types: [opened, reopened]
  reaction: eyes
permissions:
  contents: read
  issues: read
engine: copilot
timeout-minutes: 10
imports:
  - shared/repo-context.md
safe-outputs:
  add-labels:
    allowed: [bug, enhancement, question, documentation, needs-info, duplicate]
    max: 3
  add-comment:
    max: 1
  threat-detection:
    continue-on-error: false
---

# Issue triage

Triage issue #${{ github.event.issue.number }} in ${{ github.repository }}.

1. Read the issue and search for open or recently closed issues that look like duplicates.
2. Read the relevant source code to check whether the report matches the actual behaviour.
3. Apply the labels that fit, from the allowed list only. Use `duplicate` only when you can link the original issue, and `needs-info` when the report lacks what is needed to reproduce it.
4. Post one comment that summarises your understanding of the issue, links possible duplicates, points to the relevant code, and lists the missing information if any.

Do not promise a fix or a timeline.
