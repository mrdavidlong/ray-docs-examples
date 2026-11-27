# Docs: https://docs.ray.io/en/latest/ray-core/walkthrough.html#running-a-task

import time
import ray

ray.init()

@ray.remote
def slow_square(x):
    time.sleep(5)
    return x * x

start = time.time()
futures = [slow_square.remote(i) for i in range(20)]
print(ray.get(futures))
print(f"Took {time.time() - start:.1f} seconds")

input("Press Enter to exit...")
ray.shutdown()