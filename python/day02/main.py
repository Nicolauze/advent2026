import sys

WAYPOINTS = "roygbv"


def main():
    print("=== Day 02 ===")

    input_file = sys.argv[1]

    with open(input_file) as f:
        for line in f:
            inputs = [char for char in line.strip()]

            distance = 0
            w_index = 0  # waypoint index
            w_len = len(WAYPOINTS)
            for char in inputs:
                for i in range(w_index + 1, w_index + w_len + 1):
                    distance += 1
                    if WAYPOINTS[i % w_len] == char:
                        w_index = i
                        break

            print(distance)


if __name__ == "__main__":
    main()
