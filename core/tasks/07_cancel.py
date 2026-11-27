"""
Cancelling tasks.

Docs: https://docs.ray.io/en/latest/ray-core/tasks.html#cancelling-tasks

- ray.cancel(ref) cancels a pending or running task.
- Calling ray.get() on a cancelled task raises TaskCancelledError.
"""

import time
import ray

ray.init()


@ray.remote
def blocking_operation():
    time.sleep(10e6)


obj_ref = blocking_operation.remote()
ray.cancel(obj_ref)

try:
    ray.get(obj_ref)
except ray.exceptions.TaskCancelledError:
    print("Object reference was cancelled.")

ray.shutdown()
