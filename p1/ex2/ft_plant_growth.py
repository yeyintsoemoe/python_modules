#! /usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: float, age_day: int,
                 growth_rate: float = 0.8) -> None:
        self.name = name
        self.height = height
        self.age_day = age_day
        self.growth_rate = growth_rate

    def show(self) -> None:
        print(f"{self.name.capitalize()}: {self.height:.1f}cm, "
              f"{self.age_day} days old")

    def grow(self) -> None:
        self.height = round(self.height + self.growth_rate, 1)

    def age(self) -> None:
        self.age_day += 1


def main() -> None:
    plant1 = Plant("rose", 25, 30)
    print("=== Garden Plant Growth ===")
    plant1.show()
    initial = plant1.height
    for day in range(1, 8):
        print(f"=== Day {day} ===")
        plant1.grow()
        plant1.age()
        plant1.show()
    print(f"Growth this week: {round(plant1.height - initial, 1)}cm")


if __name__ == "__main__":
    main()
