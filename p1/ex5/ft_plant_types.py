#! /usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: float, age_day: int,
                 growth_rate: float = 0.8) -> None:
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
        print(f"{self._name}: {self._height:.1f}cm, "
              f"{self._age_day} days old")

    def age(self) -> None:
        self._age_day += 1

    def grow(self) -> None:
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


class Tree(Plant):
    def __init__(self, name: str, height: float, age_day: int,
                 trunk_diameter: float, growth_rate: float = 0.8) -> None:
        super().__init__(name, height, age_day, growth_rate)
        self._trunk_diameter = trunk_diameter

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self._trunk_diameter:.1f}cm")

    def produce_shade(self) -> None:
        print(f"Tree {self._name} now produces a shade of {self._height:.1f}cm"
              f" long and {self._trunk_diameter:.1f}cm wide")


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


def main() -> None:
    print("=== Garden Plant Types ===")

    print("=== Flower")
    rose = Flower("rose", 15, 10, "red")
    rose.show()
    print("[asking the rose to bloom]")
    rose.bloom()
    rose.show()

    print("\n=== Tree")
    oak = Tree("oak", 200, 365, 5)
    oak.show()
    print("[asking the oak to produce shade]")
    oak.produce_shade()

    print("\n=== Vegetable")
    tomato = Vegetable("tomato", 5, 10, "April", 2.1)
    tomato.show()

    print("[make tomato grow and age for 20 days]")
    for day in range(1, 21):
        tomato.age()
        tomato.grow()
    tomato.show()


if __name__ == "__main__":
    main()
