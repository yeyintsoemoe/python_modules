#! /usr/bin/env python3
import sys


def main() -> None:
    print("=== Command Quest ===")
    print(f"Program name: {sys.argv[0]}")
    if len(sys.argv) < 2:
        print("No arguments provided!")
    else:
        print(f"Arguments received: {len(sys.argv) - 1}")
        arg = 1
        while arg < len(sys.argv):
            print(f"Argument {arg}: {sys.argv[arg]}")
            arg += 1
    print(f"Total arguments: {len(sys.argv)}")


if __name__ == "__main__":
    main()
