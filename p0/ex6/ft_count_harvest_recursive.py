def loop(i: int) -> None:
    if (i > 0):
        loop(i - 1)
        print(f"Day {i}")


def ft_count_harvest_recursive() -> None:
    days = int(input("Days until harvest: "))
    loop(days)
    print("Harvest time!")
