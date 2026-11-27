"""
Waiting for partial results with ray.wait().

Docs: https://docs.ray.io/en/latest/ray-core/tasks.html#waiting-for-partial-results

- ray.get() blocks until ALL given tasks finish.
- ray.wait() returns as soon as num_returns tasks are ready, so you can
  process results in completion order.

Adjustment from the docs: tasks sleep for different times so the
completion order is visible.
"""

import time
import ray

ray.init()


@ray.remote
def slow_function(seconds):
    time.sleep(seconds)
    return seconds


start = time.time()
remaining = [slow_function.remote(s) for s in [4, 1, 3, 2]]

while remaining:
    ready, remaining = ray.wait(remaining, num_returns=1, timeout=None)
    print(f"{time.time() - start:4.1f}s  finished task that slept {ray.get(ready[0])}s")

ray.shutdown()
