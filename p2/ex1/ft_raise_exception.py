#! /usr/bin/env python3

def input_temperature(temp_str: str) -> int:

    temp = int(temp_str)
    if (temp > 40):
        raise ValueError(f"{temp}\u00b0C is too hot for plants"
                         f" (max 40\u00b0C)")
    elif (temp < 0):
        raise ValueError(f"{temp}\u00b0C is too cold for plants"
                         f" (min 0\u00b0C)")
    return temp


def test_temperature() -> None:
    for temp_str in ("25", "abc", "100", "-50"):
        print(f"Input data is '{temp_str}'")
        try:
            temp = input_temperature(temp_str)
        except ValueError as e:
            print(f"Caught input_temperature error: {e}")
        else:
            print(f"Temperature is now {temp}\u00b0C")
        print()

    print("All tests completed - program didn't crash!")


def main() -> None:
    print("=== Garden Temperature Checker ===\n")
    test_temperature()


if __name__ == "__main__":
    main()
