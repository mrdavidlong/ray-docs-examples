"""
Passing actor handles to tasks.

Docs: https://docs.ray.io/en/latest/ray-core/actors.html#passing-around-actor-handles

- An actor handle can be passed into tasks (or other actors), so many
  workers can call the same actor.
- The actor still processes calls one at a time, so its state stays
  consistent without locks.
- The printed values vary run to run, since the tasks run concurrently.
"""

import time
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


@ray.remote
def f(counter):
    for _ in range(10):
        time.sleep(0.1)
        counter.increment.remote()


counter = Counter.remote()

# Three tasks, each incrementing the same actor 10 times.
[f.remote(counter) for _ in range(3)]

# Watch the shared counter climb toward 30.
for _ in range(10):
    time.sleep(0.1)
    print(ray.get(counter.get_counter.remote()))

time.sleep(1)
print("Final:", ray.get(counter.get_counter.remote()))  # 30

ray.shutdown()
