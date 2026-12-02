#!/usr/bin/env python3
import sys
from collections import Counter


def main():
    print("=== Day 01 ===")

    input_file = sys.argv[1]

    with open(input_file, "r") as f:
        inputs = f.read().splitlines()

        most_common = Counter(inputs).most_common()

        a, b, c = int(most_common[0][0]), int(most_common[1][0]), int(most_common[2][0])
        z, y, x = (
            int(most_common[-1][0]),
            int(most_common[-2][0]),
            int(most_common[-3][0]),
        )

        print(f"Most common multi: {a * b * c}")
        print(f"Least common multi: {z * y * x}")


if __name__ == "__main__":
    main()
