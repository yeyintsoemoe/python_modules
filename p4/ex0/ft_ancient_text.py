#! /usr/bin/env python3
import sys
import typing


def main() -> None:
    if (len(sys.argv) != 2):
        print(f"Usage: {sys.argv[0]} <file>")
        return
    else:
        print("=== Cyber Archives Recovery ===")
        print(f"Accessing file '{sys.argv[1]}'")
        try:
            f: typing.IO[str] = open(sys.argv[1], "r")
        except OSError as e:
            print(f"Error opening file '{sys.argv[1]}': {e}")
            return
        try:
            print("---\n")
            print(f.read())
            print("\n---")
        except (OSError, UnicodeDecodeError) as e:
            print(f"Error reading file '{sys.argv[1]}': {e}")
        finally:
            f.close()
            print(f"File '{sys.argv[1]}' closed.")


if __name__ == "__main__":
    main()
