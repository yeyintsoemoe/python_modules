#! /usr/bin/env python3
import typing, random


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    names: list[str] = ["alice", "bob", "charlie", "dylan"]
    actions: list[str] = ["run", "eat", "sleep", "grab",
                          "move", "climb", "swim", "release"]
    while True:
        yield (random.choice(names), random.choice(actions))
