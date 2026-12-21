#! /usr/bin/env python3
import random

ACHIEVEMENTS: list[str] = [
        "Crafting Genius", "Strategist", "World Savior", "Speed Runner",
        "Survivor", "Master Explorer", "Treasure Hunter", "Unstoppable",
        "First Steps", "Collector Supreme", "Untouchable", "Sharp Mind",
        "Boss Slayer"]
ALL_ACHIEVEMENTS = set(ACHIEVEMENTS)


def gen_player_achievements() -> set[str]:
    count = random.randint(5, 10)
    pick = random.sample(ACHIEVEMENTS, count)
    return set(pick)


def main() -> None:
    alice = gen_player_achievements()
    bob = gen_player_achievements()
    charlie = gen_player_achievements()
    dylan = gen_player_achievements()

    print("=== Achievement Tracker System ===")
    print(f"Player Alice: {alice}\n")
    print(f"Player Bob: {bob}\n")
    print(f"Player Charlie: {charlie}\n")
    print(f"Player Dylan: {dylan}\n")

    print(f"All distinct achievements: "
          f"{set.union(alice, bob, charlie, dylan)}\n")

    print(f"Common achievements: "
          f" {set.intersection(alice, bob, charlie, dylan)}\n")

    print(f"Only Alice has: {alice.difference(bob, charlie, dylan)}")
    print(f"Only Bob has: {bob.difference(alice, charlie, dylan)}")
    print(f"Only Charlie has: {charlie.difference(bob, alice, dylan)}")
    print(f"Only Dylan has: {dylan.difference(bob, charlie, alice)}\n")

    print(f"Alice is missing: {ALL_ACHIEVEMENTS.difference(alice)}")
    print(f"Bob is missing: {ALL_ACHIEVEMENTS.difference(bob)}")
    print(f"Charlie is missing: {ALL_ACHIEVEMENTS.difference(charlie)}")
    print(f"Dylan is missing: {ALL_ACHIEVEMENTS.difference(dylan)}")


if __name__ == "__main__":
    main()
