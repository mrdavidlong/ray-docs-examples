"""
Multiple returns.

Docs: https://docs.ray.io/en/latest/ray-core/tasks.html#multiple-returns

- By default a task returns ONE object ref, even if the function returns a tuple.
- With num_returns=N, the task returns N separate refs, so each value can be
  fetched or passed on independently.
- A function with num_returns can also yield its values; they still only
  become available when the whole task completes.
"""

import ray

ray.init()


@ray.remote
def return_single():
    return 0, 1, 2


object_ref = return_single.remote()
assert ray.get(object_ref) == (0, 1, 2)
print("Single ref:", ray.get(object_ref))


@ray.remote(num_returns=3)
def return_multiple():
    return 0, 1, 2


object_ref0, object_ref1, object_ref2 = return_multiple.remote()
assert ray.get(object_ref0) == 0
assert ray.get(object_ref1) == 1
assert ray.get(object_ref2) == 2
print("Three refs:", ray.get([object_ref0, object_ref1, object_ref2]))


@ray.remote(num_returns=3)
def return_multiple_as_generator():
    for i in range(3):
        yield i


a, b, c = return_multiple_as_generator.remote()
print("From generator:", ray.get([a, b, c]))

ray.shutdown()
