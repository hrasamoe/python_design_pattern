from ex0 import CreatureFactory, Creature
from .creatures import Sproutling, Bloomelle, Morphagon, Shiftilng


class HealingCreatureFactory(CreatureFactory):
    def create_base(self) -> Creature:
        return Sproutling()

    def create_evolved(self) -> Creature:
        return Bloomelle()


class TransformCreatureFactory(CreatureFactory):
    def create_evolved(self) -> Creature:
        return Morphagon()

    def create_base(self) -> Creature:
        return Shiftilng()
