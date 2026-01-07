---
id: 0005
title: Add dev tooling and tests
stage: refactor
date: 2026-01-06
surface: agent
model: claude-sonnet-4-5-20250929
feature: 001-todo-cli
branch: 001-todo-cli
user: roohia
command: dev-tooling+tests
labels: ["tooling","tests","pytest","ruff","black","uv"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - /home/roohia/projects/h2_phase1/pyproject.toml
  - /home/roohia/projects/h2_phase1/uv.lock
  - /home/roohia/projects/h2_phase1/tests/conftest.py
  - /home/roohia/projects/h2_phase1/tests/test_commands.py
  - /home/roohia/projects/h2_phase1/tests/test_commands_errors.py
  - /home/roohia/projects/h2_phase1/tests/test_todo_store.py
  - /home/roohia/projects/h2_phase1/tests/test_todo_store_errors.py
  - /home/roohia/projects/h2_phase1/src/cli/commands.py
  - /home/roohia/projects/h2_phase1/specs/001-todo-cli/tasks.md
tests:
  - uv run ruff check .
  - uv run black .
  - uv run pytest
  - printf "exit\\n" | uv run python main.py
---

## Prompt

```text
add uv.lock file and dependencies black, pytest and ruff , also add tests folder
```

## Response snapshot

- Added dev-only tooling dependencies (black, ruff, pytest) and generated `uv.lock`.
- Created a `tests/` pytest suite that validates both the domain store (`TodoStore`) and the CLI
  command seam (`execute_line`).
- Ran formatting + lint + tests and fixed the initial failures.
- Smoke-tested `main.py` in a non-interactive way by piping `exit` into stdin.

## Outcome

- ✅ Impact: Repo now has deterministic unit tests and a locked dev toolchain, while keeping Phase I
  in-memory behavior unchanged.
- 🧪 Tests: `25 passed` via `uv run pytest`.
- 📁 Files: Added `uv.lock` and `tests/`; updated `pyproject.toml` and small formatting fix in
  `src/cli/commands.py`; marked tasks T005A–T005E complete.
- 🔁 Next prompts: If desired, run `/sp.git.commit_pr` to commit and open a PR.
- 🧠 Reflection: Keeping `execute_line(store, line)` I/O-free made the CLI testable without
  subprocesses.

## Evaluation notes (flywheel)

- Failure modes observed: Lint failures (E501 docstring line length, unused import) caught by ruff
  after black formatting.
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): Add a simple CI job to run `uv run ruff check .` and
  `uv run pytest` on every commit.
