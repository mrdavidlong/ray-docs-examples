"""
Type hints for actors.

Docs: https://docs.ray.io/en/latest/ray-core/actors.html#type-hints-and-static-typing-for-actors

- Prefer ray.remote(MyClass) over @ray.remote: the plain class keeps its type,
  so IDEs and type checkers understand it.
- Decorate methods with @ray.method to get typed remote calls.
- Annotate handles as ActorProxy[MyClass].

Open this in VS Code and hover over obj_ref to see the inferred type.
"""

import ray
from ray.actor import ActorClass, ActorProxy

ray.init()


class Counter:
    def __init__(self):
        self.value = 0

    @ray.method
    def increment(self) -> int:
        self.value += 1
        return self.value


CounterActor: ActorClass[Counter] = ray.remote(Counter)
counter: ActorProxy[Counter] = CounterActor.remote()

obj_ref: ray.ObjectRef[int] = counter.increment.remote()
print(ray.get(obj_ref))  # 1

ray.shutdown()
