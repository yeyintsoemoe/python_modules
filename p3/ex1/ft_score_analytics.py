#! /usr/bin/env python3
import sys


def main() -> None:
    print("=== Player Score Analytics ===")
    try:
        if (len(sys.argv) < 2):
            raise Exception("No scores provided. Usage: python3 "
                            "ft_score_analytics.py <score1> <score2> ...")
        flag = False
        scores: list[int] = []
        for arg in sys.argv[1:]:
            try:
                if not arg.isnumeric():
                    raise Exception(f"Invalid parameter: \'{arg}\'")
                else:
                    scores.append(int(arg))
            except Exception as e:
                flag = True
                print(f"{e}")
        if flag:
            raise Exception("No scores provided. Usage: python3 "
                            "ft_score_analytics.py <score1> <score2> ...")
    except Exception as e:
        print(f"{e}")


if __name__ == "__main__":
    main()
