"""
Actor fault tolerance: restarts and retries.

Docs: https://docs.ray.io/en/latest/ray-core/actors.html#fault-tolerance

- By default, a crashed actor is NOT restarted and its calls are NOT retried.
- max_restarts: how many times Ray recreates the actor (re-running __init__).
- max_task_retries: how many times a failed call is retried on the restarted actor.
- Restarting loses in-memory state: the counter starts over at 0.

Not a docs example: the page only describes these options, so this is a
small demo of them.
"""

import os
import time
import ray

ray.init()


@ray.remote(max_restarts=1, max_task_retries=1)
class Fragile:
    def __init__(self):
        self.calls = 0
        print("Actor (re)started")

    def work(self):
        self.calls += 1
        if self.calls == 3:
            os._exit(1)  # simulate a crash of the actor process
        return self.calls


a = Fragile.remote()
print(ray.get(a.work.remote()))  # 1
print(ray.get(a.work.remote()))  # 2
# The 3rd call crashes the process. Ray restarts the actor and retries the
# call, which now sees fresh state, so it returns 1 instead of 3.
print(ray.get(a.work.remote()))  # 1

time.sleep(2)  # give Ray time to forward worker prints to this terminal
ray.shutdown()
