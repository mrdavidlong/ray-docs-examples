"""
Generators (streaming).

Docs: https://docs.ray.io/en/latest/ray-core/ray-generator.html

- A remote function that uses `yield` streams its results: each yielded value
  becomes available as soon as it's produced, before the task finishes.
- Iterating over the returned generator gives you one object ref per value.
- Contrast with 05_multiple_returns.py, where yielded values only appear
  after the whole task completes.

The Tasks page only links to "Ray Generators"; see that page for details.
"""

import time
import ray

ray.init()


@ray.remote
def produce(n):
    for i in range(n):
        time.sleep(1)
        yield i


start = time.time()
for ref in produce.remote(4):
    print(f"{time.time() - start:4.1f}s  got {ray.get(ref)}")

ray.shutdown()
