#! /usr/bin/env python3

class GardenError(Exception):
    def __init__(self, message: str = "Unknown garden error") -> None:
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error") -> None:
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message: str = "Unknown water error") -> None:
        super().__init__(message)


def check_plant(healthy: bool) -> None:
    if not healthy:
        raise PlantError("The tomato plant is wilting!")


def check_water(level: int) -> None:
    if level < 10:
        raise WaterError("Not enough water in the tank!")


def test_plant_error() -> None:
    print("Testing PlantError...")
    try:
        check_plant(False)
    except PlantError as e:
        print(f"Caught PlantError: {e}")


def test_water_error() -> None:
    print("\nTesting WaterError...")
    try:
        check_water(5)
    except WaterError as e:
        print(f"Caught WaterError: {e}")


def test_all_garden_errors() -> None:
    print("\nTesting catching all garden errors...")
    try:
        check_plant(False)
    except GardenError as e:
        print(f"Caught GardenError: {e}")
    try:
        check_water(5)
    except GardenError as e:
        print(f"Caught GardenError: {e}")


def test_default_messages() -> None:
    print("\nTesting default messages...")
    for error in (GardenError(), PlantError(), WaterError()):
        try:
            raise error
        except GardenError as e:
            print(f"Caught default message: {e}")


def main() -> None:
    print("=== Custom Garden Errors Demo ===\n")
    test_plant_error()
    test_water_error()
    test_all_garden_errors()
    test_default_messages()
    print("\nAll custom error types work correctly!")


if __name__ == "__main__":
    main()
