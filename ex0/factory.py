from abc import ABC, abstractmethod
from .creatures import Creature, Flameling, Torragon, Pyrodon, Aquabub


class CreateFactory(ABC):
    @abstractmethod
    def create_base(self) -> Creature:
        pass

    @abstractmethod
    def create_evolved(self) -> Creature:
        pass


class FlameFactory(CreateFactory):
    def create_base(self):
        return Flameling()

    def create_evolved(self):
        return Pyrodon()


class AquaFactory(CreateFactory):
    def create_base(self):
        return Aquabub()

    def create_evolved(self):
        return Torragon()
