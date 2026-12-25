#! /usr/bin/env python3
def secure_archive(filename: str, mode: str = "r",
                   content: str = "") -> tuple[bool, str]:
    try:
        if mode == "r":
            with open(filename, "r") as f:
                return (True, f.read())
        elif mode == "w":
            with open(filename, "w") as f:
                f.write(content)
                return (True, "Content successfully written to file")
        return (False, f"Unknown action '{mode}'")
    except (OSError, UnicodeDecodeError) as e:
        return (False, str(e))


def main() -> None:
    print("=== Cyber Archives Security ===")
    print("Using'secure_archive' to read from a nonexistent file:")
    print(secure_archive("foo", "r"))

    print("Using'secure_archive' to read from an inaccessible file:")
    print(secure_archive("bar", "r"))

    print("Using'secure_archive' to read from a regular file:")
    print(secure_archive("../text.txt", "r"))

    print("Using 'secure_archive' to write previous content to a new file:")
    previous = secure_archive("../text.txt", "r")
    print(secure_archive("new_fragment.txt", "w", previous[1]))


if __name__ == "__main__":
    main()
