# Docs: https://docs.ray.io/en/latest/ray-core/walkthrough.html#running-a-task

import ray

ray.init()

@ray.remote
def square(x):
    return x * x

futures = [square.remote(i) for i in range(4)]
print(ray.get(futures))

input("Press Enter to exit...")

ray.shutdown()