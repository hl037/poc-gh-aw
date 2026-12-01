---
description: Revue de code des pull requests, publiée en commentaires de revue sans approbation.
on:
  pull_request:
    types: [opened, ready_for_review]
  reaction: eyes
if: github.event.pull_request.draft == false
permissions:
  contents: read
  pull-requests: read
engine: copilot
timeout-minutes: 15
imports:
  - shared/repo-context.md
safe-outputs:
  create-pull-request-review-comment:
    max: 10
  submit-pull-request-review:
    max: 1
    allowed-events: [COMMENT]
  threat-detection:
    continue-on-error: false
---

# Pull request review

Review pull request #${{ github.event.pull_request.number }} in ${{ github.repository }}.

1. Fetch the pull request description, its diff and the files it changes.
2. Look for correctness bugs, unhandled edge cases, mismatches between a docstring and the code, missing or weak tests, and security issues. Ignore pure style preferences.
3. For each finding you are confident about, add one review comment on the relevant line: state the problem, a concrete input that triggers it, and a suggested fix. At most 10 comments, most severe first.
4. Submit a single review with event `COMMENT` summarising the findings in a few lines. If you found nothing worth reporting, say so in one sentence.

Never approve or request changes: the decision stays with human reviewers.
