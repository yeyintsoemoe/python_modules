#! /usr/bin/env python3

def input_temperature(temp_str: str) -> None:
    try:
        temp = int(temp_str)
        if (temp > 40):
            raise ValueError(f"{temp}\u00b0C is too hot for plants"
                             f" (max 40\u00b0C)")
        elif (temp < 0):
            raise ValueError(f"{temp}\u00b0C is too cold for plants"
                             f" (min 0\u00b0C)")
    except ValueError as e:
        print(f"Caught input_temperature error: {e}")
    else:
        print(f"Temperature is now {temp}\u00b0C")


def test_temperature() -> None:
    print("Input data is 25")
    input_temperature("25")

    print("Input data is \'abc\'")
    input_temperature("abc")

    print("Input data is 100")
    input_temperature("100")

    print("Input data is -50")
    input_temperature("-50")
    print("All tests completed - program didn't crash!")


def main() -> None:
    test_temperature()


if __name__ == "__main__":
    main()
