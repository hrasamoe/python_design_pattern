#!/usr/bin/env python3
from ex0 import FlameFactory, AquaFactory, CreatureFactory


def test(factory: CreatureFactory) -> None:
    print("Testing factory")

    base = factory.create_base()
    evolved = factory.create_evolved()

    print(base.describe())
    print(base.attack())

    print(evolved.describe())
    print(evolved.attack())


def fight(first: CreatureFactory, second: CreatureFactory) -> None:
    print("Testing battle")

    v1 = first.create_base()
    v2 = second.create_base()

    print(v1.describe())
    print("vs.")
    print(v2.describe())

    print("fight!")
    print(v1.attack())
    print(v2.attack())


if __name__ == "__main__":
    flame = FlameFactory()
    aqua = AquaFactory()

    test(flame)
    print()

    test(aqua)
    print()

    fight(flame, aqua)
