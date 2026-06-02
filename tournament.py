#!/usr/bin/env python3
from ex0 import CreatureFactory, FlameFactory, AquaFactory
from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex2 import (
                BattleStrategy,
                InvalidStrategyException,
                NormalStrategy, AggressiveStrategy,
                DefensiveStrategy
                )
from typing import List


def tourtanement(
                    title: str,
                    participants: List[tuple[CreatureFactory, BattleStrategy]]
                ) -> None:
    print(title)
    opponents = []

    for creature, strategy in participants:
        c_name = (
                    creature.__class__.__name__.
                    replace("CreatureFactory", "").replace("Factory", ""))
        s_name = strategy.__class__.__name__.replace("Strategy", "")
        opponents.append(f"{c_name} + {s_name}")
    print(f" [ {', '.join(opponents)}]")
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")
    opponents_strategy = [
        (c.create_base(), strat) for c, strat in participants
    ]

    for i in range(len(opponents_strategy)):
        for j in range(i + 1, len(opponents_strategy)):
            c1, s1 = opponents_strategy[i]
            c2, s2 = opponents_strategy[j]
            print("\n* Battle *")
            print(c1.describe())
            print(" vs")
            print(c2.describe())
            print(" now fight !")
            try:
                s1.act(c1)
                s2.act(c2)
            except InvalidStrategyException as e:
                print(f"Battle error, aborting tournament: {e}")


if __name__ == "__main__":
    flame = FlameFactory()
    aqua = AquaFactory()
    healing = HealingCreatureFactory()
    transform = TransformCreatureFactory()
    normal = NormalStrategy()
    defensive = DefensiveStrategy()
    agressive = AggressiveStrategy()
    tourtanement(
                    "Tournament 0 (basic)",
                    [(flame, normal), (healing, defensive)]
                )
    print()
    tourtanement(
                    "Tournament 1 (error)",
                    [(flame, agressive), (healing, defensive)])
    print()
    tourtanement(
            "Tournament 2 (multiple)",
            [(aqua, normal), (healing, defensive), (transform, agressive)]
        )
