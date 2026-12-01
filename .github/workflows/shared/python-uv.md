---
steps:
  - name: Install uv
    uses: astral-sh/setup-uv@1db35dd8eee11c5894872e0b383ae6c406cf738d # v10.4.0
    with:
      enable-cache: false
  - name: Install project dependencies
    run: uv sync --frozen
tools:
  bash:
    - "uv run --frozen pytest:*"
    - "uv run --frozen python:*"
network:
  allowed: [python]
---

## Python tooling

The project dependencies are already installed with uv. Run the test suite with `uv run --frozen pytest` and execute Python snippets with `uv run --frozen python -c "..."`. Do not install additional packages.
