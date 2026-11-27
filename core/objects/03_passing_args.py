"""
Passing objects as arguments: top-level vs nested.

Docs: https://docs.ray.io/en/latest/ray-core/objects.html#passing-object-arguments

- Top-level ref argument: Ray de-references it. The task waits for the data
  and receives the VALUE.
- Ref nested inside a list/dict: Ray does NOT de-reference it. The task gets
  the REF and must ray.get() it. If it never does, the data is never moved
  to that machine (useful for passing data along without touching it).
- The same rule applies to actor constructors and methods.

Prints from tasks show up prefixed with the worker, e.g. (echo pid=1234).
"""

import time
import ray

ray.init()


@ray.remote
def echo(a, b, c):
    print(a, b, c)


a, b, c = ray.put(1), ray.put(2), ray.put(3)

ray.get(echo.remote(1, 2, 3))  # literal values -> prints 1 2 3
ray.get(echo.remote(a, b, c))  # top-level refs, de-referenced -> prints 1 2 3


@ray.remote
def echo_and_get(x_list):
    print("args:", x_list)  # refs, not values
    print("values:", ray.get(x_list))  # [1, 2, 3]


ray.get(echo_and_get.remote([a, b, c]))


# Actors follow the same rule.
# Adjustment from the docs: the method returns what it received, so you can
# see the difference instead of just passing.
@ray.remote
class Actor:
    def method(self, arg):
        return type(arg).__name__


obj = ray.put(2)
actor = Actor.remote()
print("by-value:    ", ray.get(actor.method.remote(obj)))    # int
print("by-reference:", ray.get(actor.method.remote([obj])))  # list (of ObjectRef)

time.sleep(2)  # give Ray time to forward worker prints to this terminal
ray.shutdown()
