"""
Remote functions and tasks.

Docs: https://docs.ray.io/en/latest/ray-core/tasks.html#ray-remote-functions

- @ray.remote turns a normal function into a Ray remote function.
- Calling .remote() returns an object ref (a future) immediately and
  schedules a task on a worker process.
- ray.get() blocks until the result is ready.
"""

import time
import ray

ray.init()


# A regular Python function, for comparison.
def normal_function():
    return 1


@ray.remote
def my_function():
    return 1


obj_ref = my_function.remote()
assert ray.get(obj_ref) == 1
print("my_function returned:", ray.get(obj_ref))


@ray.remote
def slow_function():
    time.sleep(10)
    return 1


# These calls don't block: 4 tasks start running in parallel in the background.
for _ in range(4):
    slow_function.remote()

# While this waits, open a second terminal tab and run:
#   cd ~/code/ray && source .venv/bin/activate && ray summary tasks
# You should see slow_function RUNNING: 4 and my_function FINISHED: 1.
input("Run `ray summary tasks` in another tab, then press Enter to exit...")

ray.shutdown()
