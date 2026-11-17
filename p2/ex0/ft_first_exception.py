#! /usr/bin/env python3

def input_temperature(temp_str: str) -> None:
    try:
        temp = int(temp_str)
    except ValueError:
        print(f"Caught input_temperature error: invalid literal for int() "
              f"with base 10: {temp_str}")
    else:
        print(f"Temperature is now {temp}\u00b0C")


def test_temperature() -> None:
    print("Input data is 25")
    input_temperature("25")

    print("Input data is \'abc\'")
    input_temperature("abc")

    print("All tests completed - program didn't crash!")


def main() -> None:
    test_temperature()


if __name__ == "__main__":
    main()
