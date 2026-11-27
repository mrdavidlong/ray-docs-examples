"""
Actor basics.

Docs: https://docs.ray.io/en/latest/ray-core/actors.html

- @ray.remote on a class makes its instances actors.
- Each actor runs in its own dedicated Python process (a Ray worker that is
  not reused for anything else).
- Counter.remote() returns an actor handle immediately; the process starts
  in the background.
"""

import ray

ray.init()


@ray.remote
class Counter:
    def __init__(self):
        self.value = 0

    def increment(self):
        self.value += 1
        return self.value

    def get_counter(self):
        return self.value


counter = Counter.remote()
print("Increment ->", ray.get(counter.increment.remote()))

# While this waits, run in a second terminal (in this folder):
#   ray list actors
# You should see one Counter actor in state ALIVE, with its PID.
input("Run `ray list actors` in another tab, then press Enter to exit...")

ray.shutdown()
