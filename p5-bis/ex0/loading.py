#!/usr/bin/env python3
import importlib

REAGENTS: dict[str, str] = {
    "pandas": "Data manipulation ready",
    "numpy": "Numerical computation ready",
}


def main() -> None:
    print("REAGENT STATUS: Loading reagents...")
    print("Checking dependencies:")
    missing: list[str] = []
    for name in REAGENTS:
        try:
            module = importlib.import_module(name)
        except ImportError:
            print(f"[MISSING] {name} - not installed")
            missing.append(name)
            continue
        version = getattr(module, "__version__", "unknown")
        print(f"[OK] {name} ({version}) - {REAGENTS[name]}")

    print("pip vs Poetry:")
    print("requirements.txt declares what to install; "
          "pip resolves it at install time.")
    print("pyproject.toml declares the same constraints, and Poetry pins "
          "the resolved")
    print("versions in poetry.lock so every install is identical.")

    if missing:
        print(f"Missing reagents: {', '.join(missing)}")
        print("Install with pip:    pip install -r ex0/requirements.txt")
        print("Install with Poetry: cd ex0 && poetry install")
    else:
        print("All reagents present and accounted for.")


if __name__ == "__main__":
    main()
