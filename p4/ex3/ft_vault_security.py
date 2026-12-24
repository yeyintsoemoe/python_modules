#! /usr/bin/env python3
def secure_archive(filename: str) -> tuple[True|False, str]:



def main() -> None:
    print("=== Cyber Archives Security ===")
    print("Using'secure_archive' to read from a nonexistent file:")
    secure_archive("foo")

    print("Using'secure_archive' to read from an inaccessible file:")
    secure_archive("bar")

    print("Using'secure_archive' to read from a regular file:")
    secure_archive("../text.txt")


if __name__ == "__main__":
    main()
