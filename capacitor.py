#!/usr/bin/env python3
from ex1 import (
                TransformCreatureFactory,
                TransformCapability,
                HealCapability,
                HealingCreatureFactory
                )


def test_healing_factory() -> None:
    print("Testing Creature with healing capapility")
    factory = HealingCreatureFactory()
    base = factory.create_base()
    evolued = factory.create_evolved()
    print(" base:")
    print(base.describe())
    print(base.attack())
    if isinstance(base, HealCapability):
        print(base.heal())
    print(" evolved:")
    print(evolued.describe())
    print(evolued.attack())
    if isinstance(evolued, HealCapability):
        print(evolued.heal())


def test_transform_factory() -> None:
    print("\nTesting Creature with transform capability")
    factory = TransformCreatureFactory()
    base = factory.create_base()
    evolued = factory.create_evolved()
    print(" base:")
    print(base.describe())
    print(base.attack())
    if isinstance(base, TransformCapability):
        print(base.transform())
        print(base.attack())
        print(base.revert())
    print(" evolved:")
    print(evolued.describe())
    print(evolued.attack())
    if isinstance(evolued, TransformCapability):
        print(evolued.transform())
        print(evolued.attack())
        print(evolued.revert())


if __name__ == "__main__":
    test_healing_factory()
    test_transform_factory()
