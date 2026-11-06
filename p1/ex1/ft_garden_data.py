#! /usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: int, age_day: int) -> None:
        self.name = name
        self.height = height
        self.age_day = age_day

    def show(self) -> None:
        print(f"{self.name.capitalize()}: {self.height}cm, "
              f"{self.age_day} days old")


def main() -> None:
    rose = Plant("rose", 25, 30)
    sunflower = Plant("Sunflower", 80, 45)
    cactus = Plant("cactus", 15, 120)
    print("=== Garden Plant Registry ===")
    rose.show()
    sunflower.show()
    cactus.show()


if __name__ == "__main__":
    main()
