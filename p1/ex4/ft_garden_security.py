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
        print(f"Plant created: {self._name}: {self._height:.1f}cm"
              f", {self._age_day} days old")

    def show(self) -> None:
        print(f"{self._name}: {self._height:.1f}cm, "
              f"{self._age_day} days old")

    def grow(self) -> None:
        self._height = round(self._height + self._growth_rate, 1)

    def age(self) -> None:
        self._age_day += 1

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


def main() -> None:
    print("=== Garden Security System ===")
    plant = Plant("rose", 15, 10)

    plant.set_height(25)
    plant.set_age(30)

    plant.set_height(-1)
    plant.set_age(-1)

    print("Current state: ", end="")
    plant.show()


if __name__ == "__main__":
    main()
