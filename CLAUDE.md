# CLAUDE.md

Learning repo: runnable examples from the official Ray docs (https://docs.ray.io/en/latest/).

## Layout
- `walkthrough/`: the Ray Core walkthrough. `core/<topic>/`: one folder per User Guide page.
- One file per docs section, numbered in reading order (`01_name.py`). Why: each concept stays small and rerunnable, and files sort in reading order.
- Use underscores in .py names. Why: keeps them valid Python module names.
- Each topic folder has a README.md listing the docs page and sections not covered. Why: a quick index of what's done.

## Example file conventions
- Start with a docstring: title line, blank line, `Docs: <section URL with #anchor>`, then the key ideas as bullets. Why: anyone viewing one file (e.g., on GitHub) can jump to the source section.
- Keep `import ray`, `ray.init()`, and `ray.shutdown()` in every file. Why: each file must run standalone for anyone who clones the repo.
- If worker or actor code prints, add `time.sleep(2)` before `ray.shutdown()`. Why: Ray forwards worker stdout asynchronously, and output is lost if the driver exits first.
- Mark deviations from the docs in comments ("Adjustment from the docs: ..."). Why: keeps it honest about what's verbatim vs adapted, and explains changes needed to run on a single Mac.
- Only add `input("Press Enter...")` pauses when the example needs Ray alive for inspection (dashboard, `ray list`, `ray summary`).

## Environment
- Run with `.venv/bin/python` from the repo root. Why: direnv activates the venv in interactive shells, but tool shells may not load it.
- Ray token auth is disabled via `.envrc` for local use. Never write a Ray auth token into any repo file, and never suggest exposing Ray ports (e.g., 8265) through ngrok or other tunnels. Why: with auth off, an exposed Ray port means remote code execution.
- `requirements.txt` is hand-written: only packages examples import, pinned (`pkg==x.y.z`). Never overwrite it with `pip freeze`. Why: others clone this on different platforms, and full freezes pin platform-specific dependencies.

## Workflow
- Read the current docs page before writing examples; versions change APIs.
- Run every new or changed file and confirm the output before reporting done.
- Create examples one section at a time unless asked for the whole page. Why: this is a learning repo; I want to read each file as it's made.