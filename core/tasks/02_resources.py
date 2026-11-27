"""
Specifying required resources.

Docs: https://docs.ray.io/en/latest/ray-core/tasks.html#specifying-required-resources

- Resource requirements go in @ray.remote(...) and can be overridden per call
  with .options(...).
- Ray only schedules a task when a node has enough free resources.

Adjustment from the docs: the docs example asks for num_gpus=2. Your Mac
reports 1 GPU, so that task would stay pending forever. This version uses
CPUs only so it actually runs.
"""

import ray

ray.init()


@ray.remote(num_cpus=4)
def my_function():
    return 1


print("Default (4 CPUs):", ray.get(my_function.remote()))

# Override the default resource requirements for one call.
print("Override (3 CPUs):", ray.get(my_function.options(num_cpus=3).remote()))

print("Cluster resources:", ray.cluster_resources())

ray.shutdown()
