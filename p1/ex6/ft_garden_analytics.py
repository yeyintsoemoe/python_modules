#! /usr/bin/env python3

class Plant:
    class Stats:
        def __init__(self) -> None:
            self._grow = 0
            self._age = 0
            self._show = 0

        def add_grow(self) -> None:
            self._grow += 1

        def add_age(self) -> None:
            self._age += 1

        def add_show(self) -> None:
            self._show += 1

        def display_stats(self) -> None:
            print(f"Stats: {self._grow} grow, {self._age} age, "
                  f"{self._show} show")

    def __init__(self, name: str, height: float, age_day: int,
                 growth_rate: float = 0.8) -> None:
        self._stats = Plant.Stats()
        self._name = name.capitalize()
        self._height = 0.0
        self._age_day = 0
        self._growth_rate = growth_rate
        if (height < 0):
            print(f"{self._name}: Error, "
                  f"height can't be negative")
        else:
            self._height = height
        if (age_day < 0):
            print(f"{self._name}: Error, age can't be negative")
        else:
            self._age_day = age_day

    def show(self) -> None:
        self._stats.add_show()
        print(f"{self._name}: {self._height:.1f}cm, "
              f"{self._age_day} days old")

    def age(self) -> None:
        self._stats.add_age()
        self._age_day += 1

    def grow(self) -> None:
        self._stats.add_grow()
        self._height = round(self._height + self._growth_rate, 1)

    def set_height(self, new_height: float) -> None:
        if (new_height < 0):
            print(f"{self._name}: Error, "
                  f"height can't be negative")
            print("Height update rejected")
            return
        self._height = new_height
        print(f"Height updated: {self._height}cm")

    def set_age(self, new_age: int) -> None:
        if (new_age < 0):
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
            return
        self._age_day = new_age
        print(f"Age updated: {self._age_day} days")

    def get_height(self) -> float:
        return (self._height)

    def get_age(self) -> int:
        return (self._age_day)

    def show_stats(self) -> None:
        self._stats.display_stats()

    def get_name(self) -> str:
        return (self._name)

    @staticmethod
    def age_check(days: int) -> bool:
        return days > 365

    @classmethod
    def unknown_plant(cls) -> "Plant":
        return cls("Unknown plant", 0, 0)


class Flower(Plant):
    def __init__(self, name: str, height: float, age_day: int,
                 color: str, growth_rate: float = 0.8) -> None:
        super().__init__(name, height, age_day, growth_rate)
        self._color = color
        self._bloom_flower = False

    def show(self) -> None:
        super().show()
        print(f"Color: {self._color}")
        if not self._bloom_flower:
            print(f"{self._name} has not bloomed yet")
        else:
            print(f"{self._name} is blooming beautifully!")

    def bloom(self) -> None:
        self._bloom_flower = True


class Seed(Flower):
    def __init__(self, name: str, height: float, age_day: int,
                 color: str, growth_rate: float = 0.8) -> None:
        super().__init__(name, height, age_day, color, growth_rate)
        self._seeds = 0

    def bloom(self) -> None:
        super().bloom()
        self._seeds = 42

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self._seeds}")


class Tree(Plant):
    class TreeStats(Plant.Stats):
        def __init__(self) -> None:
            super().__init__()
            self._shade = 0

        def add_shade(self) -> None:
            self._shade += 1

        def display_stats(self) -> None:
            super().display_stats()
            print(f"{self._shade} shade")

    def __init__(self, name: str, height: float, age_day: int,
                 trunk_diameter: float, growth_rate: float = 0.8) -> None:
        super().__init__(name, height, age_day, growth_rate)
        self._tree_stats = Tree.TreeStats()
        self._stats = self._tree_stats
        self._trunk_diameter = trunk_diameter

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self._trunk_diameter:.1f}cm")

    def produce_shade(self) -> None:
        self._tree_stats.add_shade()
        print(f"Tree {self._name} now produces a shade of {self._height:.1f}cm"
              f" long and {self._trunk_diameter:.1f}cm wide.")


class Vegetable(Plant):
    def __init__(self, name: str, height: float, age_day: int,
                 harvest_season: str, growth_rate: float = 0.8) -> None:
        super().__init__(name, height, age_day, growth_rate)
        self._harvest_season = harvest_season
        self._nutritional_value = 0.0

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self._harvest_season}")
        print(f"Nutritional value: {round(self._nutritional_value)}")

    def age(self) -> None:
        super().age()
        self._nutritional_value += 0.001

    def grow(self) -> None:
        super().grow()
        self._nutritional_value += 1


def display_stats(plant: Plant) -> None:
    print(f"[statistics for {plant.get_name()}]")
    plant.show_stats()


def main() -> None:
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.age_check(30)}")
    print(f"Is 400 days more than a year? -> {Plant.age_check(400)}\n")

    print("=== Flower")
    rose = Flower("rose", 15, 10, "red")
    rose.show()
    display_stats(rose)
    print("[Asking rose to grow and bloom]")
    rose.grow()
    rose.bloom()
    rose.show()
    display_stats(rose)

    print("\n=== Tree")
    oak = Tree("oak", 200, 365, 5)
    oak.show()
    display_stats(oak)
    print("[asking oak to produce shade]")
    oak.produce_shade()
    display_stats(oak)

    print("\n=== Seed")
    sunflower = Seed("sunflower", 80, 45, "yellow")
    sunflower.show()
    print("[make sunflower grow, age and bloom]")
    sunflower.grow()
    sunflower.age()
    sunflower.bloom()
    sunflower.show()
    display_stats(sunflower)

    print("\n=== Anonymous")
    unknown = Plant.unknown_plant()
    unknown.show()
    display_stats(unknown)


if __name__ == "__main__":
    main()
