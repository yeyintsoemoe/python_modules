#! /usr/bin/env python3
import typing
import random


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    names: list[str] = ["alice", "bob", "charlie", "dylan"]
    actions: list[str] = ["run", "eat", "sleep", "grab",
                          "move", "climb", "swim", "release"]
    while True:
        yield (random.choice(names), random.choice(actions))


def consume_event(
        events: list[tuple[str, str]],
        ) -> typing.Generator[tuple[str, str], None, None]:
    while events:
        index = random.randrange(len(events))
        yield events.pop(index)


def main() -> None:
    print("=== Game Data Stream Processor ===")
    event = gen_event()
    for i in range(1000):
        name, action = next(event)
        print(f"Event {i}: Player {name} did action {action}")

    events: list[tuple[str, str]] = []
    for _ in range(10):
        events.append(next(event))
    print(f"Built list of 10 events: {events}")
    for picked in consume_event(events):
        print(f"Got event from list: {picked}")
        print(f"Remains in list: {events}\n")


if __name__ == "__main__":
    main()
