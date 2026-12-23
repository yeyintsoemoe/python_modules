#! /usr/bin/env python3
import random


def main() -> None:
    print("=== Game Data Alchemist ===")
    names: list[str] = ['Alice', 'bob', 'Charlie', 'dylan', 'Emma', 'Gregory',
                        'john', 'kevin', 'Liam']
    print(f"Initial list of players: {names}")
    cap = [name.capitalize() for name in names]
    print(f"New list with all names capitalized: {cap}")

    filtered = [name for name in names if name[0].isupper()]
    print(f"New list of capitalized names only: {filtered}")

    scores = {name: random.randint(0, 1000) for name in cap}
    print(f"Score dict: {scores}")

    average = sum(scores.values()) / len(scores)
    print(f"Score average is: {average}")
    high_scores = {name: scores[name] for name in scores
                   if scores[name] > average}
    print(f"High scores: {high_scores}")


if __name__ == "__main__":
    main()
