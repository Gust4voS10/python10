import functools
import operator
from typing import Any
from collections.abc import Callable


def spell_reducer(spells: list[int], operation: str) -> int:
    if not spells:
        return 0
    ops = {
        "add": operator.add,
        "multiply": operator.mul,
        "max": max,
        "min": min
    }
    if operation not in ops:
        raise ValueError("Unknown operation")
    return functools.reduce(ops[operation], spells)


def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:
    return {
        "fire": functools.partial(base_enchantment, 50, "Fire"),
        "ice": functools.partial(base_enchantment, 50, "Ice"),
        "lightning": functools.partial(base_enchantment, 50, "Lightning")
    }


@functools.lru_cache(maxsize=None)
def memoized_fibonacci(n: int) -> int:
    if n < 2:
        return n
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


@functools.singledispatch
def spell_dispatcher(spell: Any) -> str:
    return "Unknown spell type"


@spell_dispatcher.register(int)
def _(spell: int) -> str:
    return f"Damage spell: {spell} damage"


@spell_dispatcher.register(str)
def _(spell: str) -> str:
    return f"Enchantment: {spell}"


@spell_dispatcher.register(list)
def _(spell: list) -> str:
    return f"Multi-cast: {len(spell)} spells"


if __name__ == "__main__":
    print("Testing spell reducer...")
    spells_list = [10, 20, 30, 40]
    print(f"Sum: {spell_reducer(spells_list, 'add')}")
    print(f"Product: {spell_reducer(spells_list, 'multiply')}")
    print(f"Max: {spell_reducer(spells_list, 'max')}")

    print("\nTesting memoized fibonacci...")
    indices = [0, 1, 10, 15]
    for i in indices:
        print(f"Fib({i}): {memoized_fibonacci(i)}")

    print("\nTesting spell dispatcher...")
    print(spell_dispatcher(42))
    print(spell_dispatcher("fireball"))
    print(spell_dispatcher([1, 2, 3]))
    print(spell_dispatcher(3.14))