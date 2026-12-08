import sys

WAYPOINTS = "roygbv"


def get_distance(program: list[str]) -> int:
    distance = 0
    w_index = 0  # waypoint index
    w_len = len(WAYPOINTS)
    for char in program:
        for i in range(w_index + 1, w_index + w_len + 1):
            distance += 1
            if WAYPOINTS[i % w_len] == char:
                w_index = i
                break

    return distance


def rearrange_program(program: list[str]) -> list[str]:
    w_optimal = WAYPOINTS[0] + WAYPOINTS[:0:-1]
    return sorted(program, key=lambda char: w_optimal.index(char))


def main():
    print("=== Day 02 ===")

    input_file = sys.argv[1]

    with open(input_file) as f:
        programs = [[char for char in line.strip()] for line in f]

    print("Part 1")
    for program in programs:
        print(get_distance(program))

    print("Part 2")
    for program in programs:
        new_program = rearrange_program(program)

        print(get_distance(new_program))


if __name__ == "__main__":
    main()
