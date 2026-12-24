#! /usr/bin/env python3
import sys
import typing


def main() -> None:
    if (len(sys.argv) != 2):
        print(f"Usage: {sys.argv[0]} <file>")
        return
    else:
        print("=== Cyber Archives Recovery & Preservation ===")
        print(f"Accessing file '{sys.argv[1]}'")
        try:
            f: typing.IO[str] = open(sys.argv[1], "r")
        except OSError as e:
            print(f"Error opening file '{sys.argv[1]}': {e}")
            return
        content = ""
        try:
            print("---\n")
            content = f.read()
            print(content)
            print("\n---")
        except (OSError, UnicodeDecodeError) as e:
            print(f"Error reading file '{sys.argv[1]}': {e}")
            return
        finally:
            f.close()
            print(f"File '{sys.argv[1]}' closed.")

        print("Transform data:\n---\n")
        transformed = ""
        for line in content.splitlines():
            transformed += line + "#\n"
        print(transformed)
        print("---\n")

        name: str = input("Enter new file name (or empty): ")
        if name == "":
            print("Not saving data.")
            return
        else:
            try:
                print(f"Saving data to '{name}'")
                f = open(name, "w")
            except OSError as e:
                print(f"Error opening file '{name}': {e}")
                return
            try:
                f.write(transformed)
                print(f"Data saved in file '{name}'")
            except (OSError, ValueError) as e:
                print(f"Error writing file '{name}': {e}")
            finally:
                f.close()


if __name__ == "__main__":
    main()
