"""
Calling actors: parallel across actors, serial within one actor.

Docs: https://docs.ray.io/en/latest/ray-core/actors.html#calling-the-actor

- Methods on DIFFERENT actors run in parallel.
- Methods on the SAME actor run one at a time, in call order, and share state.
- State is per actor instance: class-level variables are NOT shared across
  actors, because each actor is a separate process.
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


# Ten separate actors: each starts at 0, so each returns 1.
counters = [Counter.remote() for _ in range(10)]
print(ray.get([c.increment.remote() for c in counters]))  # [1, 1, ..., 1]

# Five calls to the same actor: serial, shared state.
print(ray.get([counters[0].increment.remote() for _ in range(5)]))  # [2, 3, 4, 5, 6]

ray.shutdown()
