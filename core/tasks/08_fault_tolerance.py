"""
Fault tolerance: retries.

Docs: https://docs.ray.io/en/latest/ray-core/tasks.html#fault-tolerance

- Ray retries tasks that fail due to system failures (e.g., a worker crash)
  by default.
- Application exceptions are NOT retried unless you set retry_exceptions=True.
- max_retries caps how many retries happen.

Not a docs example: the page only describes these options, so this is a
small demo of them.
"""

import random
import ray

ray.init()


@ray.remote(max_retries=5, retry_exceptions=True)
def flaky():
    if random.random() < 0.6:
        raise ValueError("random failure")
    return "succeeded"


print("Result:", ray.get(flaky.remote()))

ray.shutdown()
