#! /usr/bin/env python3
import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        raw = input("Enter new coordinates as floats in format 'x,y,z': ")
        try:
            sx, sy, sz = raw.split(",")
        except ValueError:
            print("Invalid Syntax")
            continue
        coords: list[float] = []
        try:
            for param in (sx, sy, sz):
                coords.append(float(param))
            return (coords[0], coords[1], coords[2])
        except ValueError as e:
            print(f"Error on parameter '{param}': {e}")


def main() -> None:
    print("=== Game Coordinate System ===")
    print("Get a first set of coordinates")
    first_set = get_player_pos()
    x2 = y2 = z2 = 0.0
    print(f"Got a first tuple: {first_set}")
    x1, y1, z1 = first_set
    print(f"It includes: X={x1}, Y={y1}, Z={z1}")
    distance = math.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2)
    print(f"Distance to center: {round(distance, 4)}")

    print("Get a second set of coordinates")
    second_set = get_player_pos()
    x2, y2, z2 = second_set
    distance = math.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2)
    print(f"Distance betwen the 2 sets of coordinates: {round(distance, 4)}")


if __name__ == "__main__":
    main()
