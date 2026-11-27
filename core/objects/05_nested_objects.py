"""
Nested objects.

Docs: https://docs.ray.io/en/latest/ray-core/objects.html#nested-objects

- An object can contain refs to other objects.
- Ray keeps the inner object alive (reference counting) as long as any outer
  object that refers to it exists.
- Getting the outer object returns the inner REF, not its value.
"""

import ray

ray.init()

object_ref = ray.put("inner value")
object_ref_2 = ray.put([object_ref])

outer = ray.get(object_ref_2)
print("outer:", outer)  # [ObjectRef(...)]
print("inner:", ray.get(outer[0]))  # inner value

ray.shutdown()
