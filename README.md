# Ray Docs Examples

Runnable examples and notes from working through the official
[Ray documentation](https://docs.ray.io/en/latest/), organized to
mirror the docs. Many examples are adapted from the docs, with added
comments and small changes so they run on a single machine.

Tested with Python 3.14 and Ray 2.60.1 on macOS.

## Structure

- `walkthrough/`: the [Ray Core walkthrough](https://docs.ray.io/en/latest/ray-core/walkthrough.html) (tasks, actors, objects)
- `core/tasks/`: deep dive into [Ray Tasks](https://docs.ray.io/en/latest/ray-core/tasks.html), one file per section

## Setup

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

Optional: with [direnv](https://direnv.net/) installed, run `direnv allow`
once and the `.envrc` will activate the venv automatically when you
enter this folder.

## Running examples

From the repo root, with the venv active:

    python walkthrough/01-tasks/square.py
    python core/tasks/04_wait.py

## Note on Ray auth

`.envrc` sets `RAY_AUTH_MODE=disabled` for convenience during local
learning, since Ray binds to `127.0.0.1`. Keep token auth enabled for any
cluster reachable over a network, and never expose Ray ports through
tunnels (like ngrok) while auth is disabled.