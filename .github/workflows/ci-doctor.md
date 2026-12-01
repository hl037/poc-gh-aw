---
description: Diagnostic des échecs du workflow CI sur master.
on:
  workflow_run:
    workflows: [CI]
    types: [completed]
    branches: [master]
if: github.event.workflow_run.conclusion == 'failure'
permissions:
  actions: read
  contents: read
  issues: read
  pull-requests: read
engine: copilot
timeout-minutes: 15
imports:
  - shared/repo-context.md
tools:
  github:
    toolsets: [default, actions]
safe-outputs:
  create-issue:
    title-prefix: "[ci-doctor] "
    labels: [ci, automated]
    max: 1
  add-comment:
    target: "*"
    max: 1
  threat-detection:
    continue-on-error: false
---

# CI doctor

The `CI` workflow run ${{ github.event.workflow_run.id }} failed on `master` in ${{ github.repository }} (commit ${{ github.event.workflow_run.head_sha }}).

1. Download the logs of the failed jobs and identify the first real error.
2. Classify the failure: test regression, flaky test, dependency or toolchain change, infrastructure problem.
3. Find the commit that most likely introduced it, by comparing with the last successful run on `master`.
4. Search the open issues labelled `ci`. If one already tracks this failure, add a comment to it with the new run link and anything new you learned. Otherwise open an issue with the classification, the relevant log excerpt (secrets redacted), the suspected commit and a suggested fix.
