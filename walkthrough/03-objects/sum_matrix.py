"""
Ray objects: the object store, ray.put(), and object references.

Docs: https://docs.ray.io/en/latest/ray-core/walkthrough.html#passing-objects

The docs list three ways to work with objects:
1. Implicit creation: values returned by tasks/actors are stored automatically,
   and the caller gets back an object reference.
2. Explicit creation: ray.put() places data from your script into the store.
3. Passing references: refs can be passed to other tasks/actors, avoiding
   unnecessary copies and enabling lazy execution.

Note: ray.put() (#2) is only useful together with passing references (#3).
Passing references, however, is also useful on its own with refs from #1.
"""

import numpy as np
import ray

ray.init()


@ray.remote
def make_matrix(size):
    # Creates the data inside a worker. The return value is stored in the
    # object store automatically (implicit creation), and the caller only
    # gets back a reference.
    return np.ones((size, size))


@ray.remote
def sum_matrix(matrix):
    # When a reference is passed as an argument, Ray resolves it automatically:
    # this function receives the actual numpy array, not the reference.
    return np.sum(matrix)


# Baseline: passing a literal value.
# Ray implicitly puts the array into the object store for this call.
# Fine for one call, but it would copy the data again on every call.
print(ray.get(sum_matrix.remote(np.ones((100, 100)))))  # -> 10000.0

# Explicit creation (ray.put) + passing the reference.
# The ~8 MB array is stored once. Reusing matrix_ref across many tasks
# shares that single copy instead of re-uploading it per call.
matrix_ref = ray.put(np.ones((1000, 1000)))
print(ray.get(sum_matrix.remote(matrix_ref)))  # -> 1000000.0

# Implicit creation (a task's return value) + passing the reference.
# make_matrix's output stays in the object store and goes straight to
# sum_matrix. The script never touches the matrix itself, only the final sum.
# sum_matrix is scheduled immediately and runs once matrix_ref2 is ready
# (lazy execution).
matrix_ref2 = make_matrix.remote(1000)
print(ray.get(sum_matrix.remote(matrix_ref2)))  # -> 1000000.0

ray.shutdown()