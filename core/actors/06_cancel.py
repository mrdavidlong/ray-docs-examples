"""
Cancelling actor tasks.

Docs: https://docs.ray.io/en/latest/ray-core/actors.html#cancelling-actor-tasks

How cancellation behaves depends on the actor type:
- Async actors: Ray cancels the asyncio.Task, raising CancelledError at the
  next `await`.
- Regular (sync) actors: Ray can't interrupt a running method. It sets a flag
  that the method must check with ray.get_runtime_context().is_canceled().
Cancellation is best-effort.
"""

import asyncio
import time
import ray

ray.init()


# Part 1: async actor
@ray.remote
class AsyncActor:
    async def f(self):
        try:
            await asyncio.sleep(5)
        except asyncio.CancelledError:
            print("Actor task canceled.")


actor = AsyncActor.remote()
ref = actor.f.remote()
time.sleep(1)  # let the task get scheduled
ray.cancel(ref)

try:
    ray.get(ref)
except ray.exceptions.RayTaskError:
    print("Async: object reference was cancelled.")


# Part 2: sync actor that checks for cancellation
@ray.remote
class SyncActor:
    def __init__(self):
        self.is_canceled = False

    def long_running_method(self):
        for _ in range(100):
            if ray.get_runtime_context().is_canceled():
                self.is_canceled = True
                print("Actor task canceled, cleaning up...")
                return "canceled"
            time.sleep(0.1)
        return "completed"

    def get_cancel_status(self):
        return self.is_canceled


actor = SyncActor.remote()
ref = actor.long_running_method.remote()
time.sleep(1)
ray.cancel(ref)

try:
    ray.get(ref)
except ray.exceptions.TaskCancelledError:
    print("Sync: actor task was cancelled")

print("Actor detected cancellation:", ray.get(actor.get_cancel_status.remote()))

time.sleep(2)  # give Ray time to forward worker prints to this terminal
ray.shutdown()
