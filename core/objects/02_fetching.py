"""
Fetching object data with ray.get().

Docs: https://docs.ray.io/en/latest/ray-core/objects.html#fetching-object-data

- ray.get(ref) returns the value; ray.get([refs]) fetches several in parallel.
- If the object lives on another node, ray.get downloads it.
- numpy arrays come back zero-copy, backed by shared object store memory.
- timeout= raises GetTimeoutError (a TimeoutError subclass) instead of
  blocking forever.
"""

import time
import ray
from ray.exceptions import GetTimeoutError

ray.init()

obj_ref = ray.put(1)
assert ray.get(obj_ref) == 1

assert ray.get([ray.put(i) for i in range(3)]) == [0, 1, 2]
print("single and multiple gets OK")


@ray.remote
def long_running_function():
    time.sleep(8)


obj_ref = long_running_function.remote()
try:
    ray.get(obj_ref, timeout=4)
except GetTimeoutError:
    print("`get` timed out.")

ray.shutdown()
