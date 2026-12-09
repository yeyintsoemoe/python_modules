#! /bin/usr/env python3
import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        raw = input("Enter new coordinates as floats in format 'x,y,z': ")
        try:
            sx, sy, sz = raw.split(",")
        except ValueError:
            print("Invalid Syntax")
            continue
        try:
            return (float(sx), float(sy), float(sz))
        except ValueError as e:
            print(f"Error on parameter ...: {e}")


