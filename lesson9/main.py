from abc import ABC, abstractmethod


def main():
    class Swimmable(ABC):
        @abstractmethod
        def swim(self) -> str:
            pass

    class Walkable(ABC):
        @abstractmethod
        def walk(self) -> str:
            pass

    class Flyable(ABC):
        @abstractmethod
        def fly(self) -> str:
            pass

    class Jumpable(ABC):
        @abstractmethod
        def jump(self) -> str:
            pass

    class Runnable(ABC):
        @abstractmethod
        def run(self) -> str:
            pass

    class Slitherable(ABC):
        @abstractmethod
        def slither(self) -> str:
            pass

    # ---------------------------------------------------------------

    class Animal:
        _species_name: str = "Unknown"
        _default_weight: float = 1.0
        _default_habitat: str = "Unknown"
        _default_blood_type: str = "unknown"

        def __init__(
            self,
            nickname: str | None = None,
            weight: float | None = None,
            habitat: str | None = None,
            blood_type: str | None = None,
        ):
            self.nickname = nickname or self._species_name
            self.weight = weight if weight is not None else self._default_weight
            self.habitat = habitat or self._default_habitat
            self.blood_type = blood_type or self._default_blood_type

        def name(self) -> str:
            return self.nickname

        def species(self) -> str:
            return self._species_name

        def __str__(self):
            return (
                f"{self.nickname} the {self._species_name} "
                f"(weight={self.weight}kg, habitat={self.habitat}, blood_type={self.blood_type})"
            )

    class Mammal(Animal):
        def __init__(
            self,
            nickname: str | None = None,
            weight: float | None = None,
            habitat: str | None = None,
        ):
            super().__init__(
                nickname=nickname, weight=weight, habitat=habitat, blood_type="warm-blooded"
            )

        def give_birth(self):
            return f"{self.name()} gives birth to live young."

    class Bird(Animal):
        def __init__(
            self,
            nickname: str | None = None,
            weight: float | None = None,
            habitat: str | None = None,
        ):
            super().__init__(
                nickname=nickname, weight=weight, habitat=habitat, blood_type="warm-blooded"
            )

        def lay_eggs(self):
            return f"{self.name()} lays eggs."

    class Fish(Animal):
        def __init__(
            self,
            nickname: str | None = None,
            weight: float | None = None,
            habitat: str | None = None,
        ):
            super().__init__(
                nickname=nickname, weight=weight, habitat=habitat, blood_type="cold-blooded"
            )

        def lay_eggs(self):
            return f"{self.name()} lays many eggs in water."

    class Reptile(Animal):
        def __init__(
            self,
            nickname: str | None = None,
            weight: float | None = None,
            habitat: str | None = None,
        ):
            super().__init__(
                nickname=nickname, weight=weight, habitat=habitat, blood_type="cold-blooded"
            )

        def shed_skin(self):
            return f"{self.name()} sheds its skin regularly."

    # ---------------------------------------------------------------

    class Whale(Mammal, Swimmable):
        _species_name = "Whale"
        _default_weight = 25000
        _default_habitat = "ocean"

        def __init__(
            self,
            nickname: str | None = None,
            weight: float | None = None,
            habitat: str | None = None,
        ):
            super().__init__(nickname=nickname, weight=weight, habitat=habitat)

        def swim(self):
            return f"{self.name()} Whale swims in the ocean."

    class Dolphin(Mammal, Swimmable):
        _species_name = "Dolphin"
        _default_weight = 150
        _default_habitat = "ocean"

        def __init__(
            self,
            nickname: str | None = None,
            weight: float | None = None,
            habitat: str | None = None,
        ):
            super().__init__(nickname=nickname, weight=weight, habitat=habitat)

        def swim(self):
            return f"{self.name()} Dolphin swims."

    class Eagle(Bird, Flyable):
        _species_name = "Eagle"
        _default_weight = 6
        _default_habitat = "mountains"

        def __init__(
            self,
            nickname: str | None = None,
            weight: float | None = None,
            habitat: str | None = None,
        ):
            super().__init__(nickname=nickname, weight=weight, habitat=habitat)

        def fly(self):
            return f"{self.name()} Eagle flies."

    class Kangaroo(Mammal, Walkable, Jumpable):
        _species_name = "Kangaroo"
        _default_weight = 85
        _default_habitat = "Australia"

        def __init__(
            self,
            nickname: str | None = None,
            weight: float | None = None,
            habitat: str | None = None,
        ):
            super().__init__(nickname=nickname, weight=weight, habitat=habitat)

        def walk(self):
            return f"{self.name()} Kangaroo walks."

        def jump(self):
            return f"{self.name()} Kangaroo jumps!"

    class Penguin(Bird, Swimmable, Walkable):
        _species_name = "Penguin"
        _default_weight = 30
        _default_habitat = "Antarctic"

        def __init__(
            self,
            nickname: str | None = None,
            weight: float | None = None,
            habitat: str | None = None,
        ):
            super().__init__(nickname=nickname, weight=weight, habitat=habitat)

        def swim(self):
            return f"{self.name()} Penguin swims."

        def walk(self):
            return f"{self.name()} Penguin waddles."

    class Ostrich(Bird, Runnable, Walkable):
        _species_name = "Ostrich"
        _default_weight = 120
        _default_habitat = "Africa"

        def __init__(
            self,
            nickname: str | None = None,
            weight: float | None = None,
            habitat: str | None = None,
        ):
            super().__init__(nickname=nickname, weight=weight, habitat=habitat)

        def run(self):
            return f"{self.name()} Ostrich runs"

        def walk(self):
            return f"{self.name()} Ostrich walks."

    class Bat(Mammal, Flyable):
        _species_name = "Bat"
        _default_weight = 0.03
        _default_habitat = "forests"

        def __init__(
            self,
            nickname: str | None = None,
            weight: float | None = None,
            habitat: str | None = None,
        ):
            super().__init__(nickname=nickname, weight=weight, habitat=habitat)

        def fly(self):
            return f"{self.name()} Bat flies."

    class Snake(Reptile, Slitherable):
        _species_name = "Snake"
        _default_weight = 5
        _default_habitat = "jungles"

        def __init__(
            self,
            nickname: str | None = None,
            weight: float | None = None,
            habitat: str | None = None,
        ):
            super().__init__(nickname=nickname, weight=weight, habitat=habitat)

        def slither(self):
            return f"{self.name()} Snake slithers."

    class Salmon(Fish, Swimmable, Jumpable):
        _species_name = "Salmon"
        _default_weight = 7
        _default_habitat = "rivers, ocean"

        def __init__(
            self,
            nickname: str | None = None,
            weight: float | None = None,
            habitat: str | None = None,
        ):
            super().__init__(nickname=nickname, weight=weight, habitat=habitat)

        def swim(self):
            return f"{self.name()} Salmon swims."

        def jump(self):
            return f"{self.name()} Salmon jumps."

    # ---------------------------------------------------------------

    whale = Whale(nickname="Wally", weight=30000)
    dolphin = Dolphin(nickname="Sunny", weight=120)
    bat = Bat(nickname="Bruce", weight=0.04)
    penguin = Penguin(nickname="Pingu", weight=33)
    kangaroo = Kangaroo(nickname="Jack", weight=90)
    ostrich = Ostrich(nickname="Speedy", weight=115)
    eagle = Eagle(nickname="Storm", weight=8)
    snake = Snake(nickname="Sly")
    salmon = Salmon(nickname="Silver", weight=12, habitat="Kamchatka river")

    animals = [whale, dolphin, bat, penguin, kangaroo, ostrich, eagle, snake, salmon]

    for animal in animals:
        print(animal)
        if hasattr(animal, "give_birth"):
            print("  birth:", animal.give_birth())
        if hasattr(animal, "lay_eggs"):
            print("  eggs:", animal.lay_eggs())
        if hasattr(animal, "shed_skin"):
            print("  sheds skin:", animal.shed_skin())
        if isinstance(animal, Swimmable):
            print("  swim:", animal.swim())
        if isinstance(animal, Flyable):
            print("  fly:", animal.fly())
        if isinstance(animal, Walkable):
            print("  walk:", animal.walk())
        if isinstance(animal, Jumpable):
            print("  jump:", animal.jump())
        if isinstance(animal, Runnable):
            print("  run:", animal.run())
        if isinstance(animal, Slitherable):
            print("  slither:", animal.slither())
        print()


if __name__ == "__main__":
    main()
