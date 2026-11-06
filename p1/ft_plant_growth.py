#! /usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: float, age_day: int) -> None:
        self.name = name
        self.height = height
        self.age_day = age_day

    def show(self) -> None:
        print(f"{self.name.capitalize()}: {self.height}cm, "
              f"{self.age} days old")

    def grow(self) -> None:
        self.height = round(self.height + 0.8, 1)

    def age(self) -> None:
        self.age_day += 1
