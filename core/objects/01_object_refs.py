"""
Object refs.

Docs: https://docs.ray.io/en/latest/ray-core/objects.html

- An object ref is a pointer/ID to a remote object in the object store,
  similar to a future.
- Refs come from two places: remote calls (.remote()) and ray.put().
- Remote objects are immutable, so Ray can copy them to many nodes without
  keeping the copies in sync.
"""

import ray

ray.init()


@ray.remote
def make_value():
    return 42


ref_from_put = ray.put(1)
ref_from_task = make_value.remote()

print("ref from ray.put():", ref_from_put)
print("ref from a task:   ", ref_from_task)
print("values:", ray.get([ref_from_put, ref_from_task]))  # [1, 42]

ray.shutdown()
