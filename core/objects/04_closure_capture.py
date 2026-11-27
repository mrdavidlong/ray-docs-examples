"""
Closure capture of objects.

Docs: https://docs.ray.io/en/latest/ray-core/objects.html#closure-capture-of-objects

- A task can use refs defined outside it (captured in its closure) instead of
  receiving them as arguments.
- Handy for sharing one large object across many tasks.
- Caveat: the captured ref is pinned, so the object is NOT freed until the
  job ends. See the docs' anti-pattern page on closure-capturing large objects.
"""

import time
import ray

ray.init()

a, b, c = ray.put(1), ray.put(2), ray.put(3)


@ray.remote
def print_via_capture():
    print(ray.get([a, b, c]))


ray.get(print_via_capture.remote())  # prints [1, 2, 3]

time.sleep(2)  # give Ray time to forward worker prints to this terminal
ray.shutdown()
