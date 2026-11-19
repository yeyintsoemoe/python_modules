#! /usr/bin/env python3

def garden_operations(operation_number: int) -> None:

    if operation_number == 0:
        int("abc")
    elif operation_number == 1:
        1 / 0
    elif operation_number == 2:
        open("text.txt", "r")
    elif operation_number == 3:
        "abc" + 1
    else:
        return


def test_error_types() -> None:

    i = 0
    while (i <= 4):
        try:
            print(f"Testing operation {i}..")
            garden_operations(i)
        except ValueError as e:
            print(f"Caught ValueError: {e}")
        except ZeroDivisionError as e:
            print(f"Caught ZeroDivisionError: {e}")
        except FileNotFoundError as e:
            print(f"Caught FileNotFoundError: {e}")
        except TypeError as e:
            print(f"Caught TypeError: {e}")
        else:
            print("Operation completed successfully")
        i += 1


def main() -> None:
    test_error_types()
    print("All error types tested successfully!")


if __name__ == "__main__":
    main()
