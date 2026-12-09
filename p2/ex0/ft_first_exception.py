#! /usr/bin/env python3

def input_temperature(temp_str: str) -> int:
    return (int(temp_str))


def test_temperature() -> None:
    print("Input data is 25")
    temp_str = "25"

    try:
        temp = input_temperature(temp_str)
    except ValueError:
        print(f"Caught input_temperature error: invalid literal for int() "
              f"with base 10: {temp_str}")
    else:
        print(f"Temperature is now {temp}\u00b0C")

    print("Input data is \'abc\'")
    try:
        input_temperature("abc")
    except ValueError:
        print(f"Caught input_temperature error: invalid literal for int() "
              f"with base 10: {temp_str}")
    else:
        print(f"Temperature is now {temp}\u00b0C")
    print("All tests completed - program didn't crash!")


def main() -> None:
    test_temperature()


if __name__ == "__main__":
    main()
