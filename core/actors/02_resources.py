"""
Specifying required resources for actors.

Docs: https://docs.ray.io/en/latest/ray-core/actors.html#specifying-required-resources

- Resource requirements in @ray.remote(...) are reserved for the actor's
  whole lifetime, not per method call.
- Fractional GPUs (0.5) let two actors share one GPU.

Note: this works on your Mac because Ray reports 1 GPU. On a machine with
no GPU, the actor would stay pending forever.
"""

import ray

ray.init()


@ray.remote(num_cpus=2, num_gpus=0.5)
class Actor:
    def where(self):
        ctx = ray.get_runtime_context()
        return f"node {ctx.get_node_id()[:8]}..., gpu ids {ray.get_gpu_ids()}"


a = Actor.remote()
print("Actor running on:", ray.get(a.where.remote()))
print("Available after reserving:", ray.available_resources())

ray.shutdown()
