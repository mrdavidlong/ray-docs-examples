"""
Passing object refs to tasks.

Docs: https://docs.ray.io/en/latest/ray-core/tasks.html#passing-object-refs-to-ray-tasks

- An object ref can be passed as an argument; inside the task it arrives as
  the underlying value, not the ref.
- The second task won't run until the first finishes (Ray tracks the dependency).
- On a multi-node cluster, the value is sent over the network to wherever the
  second task runs.
"""

import ray

ray.init()


@ray.remote
def my_function():
    return 1


@ray.remote
def function_with_an_argument(value):
    return value + 1


obj_ref1 = my_function.remote()
assert ray.get(obj_ref1) == 1

# Pass the ref directly, without calling ray.get() first.
obj_ref2 = function_with_an_argument.remote(obj_ref1)
assert ray.get(obj_ref2) == 2
print("Chained result:", ray.get(obj_ref2))

ray.shutdown()
