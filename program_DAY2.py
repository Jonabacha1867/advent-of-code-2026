# Advent of Code - Day 2

COLOURS = "roygbv"   # order of the colours round the wheel


def get_distance(position, colour):
    # how far to turn from the current position to reach the colour
    distance = (COLOURS.index(colour) - position) % 6
    if distance == 0:
        distance = 6    # already on it so has to go all the way round
    return distance


def part1(program):
    position = 0
    total = 0
    for colour in program:
        distance = get_distance(position, colour)
        total = total + distance
        position = (position + distance) % 6
    return total


def part2(program):
    # count how many of each colour there are
    counts = {}
    for colour in program:
        if colour in counts:
            counts[colour] += 1
        else:
            counts[colour] = 1

    position = 0
    total = 0
    for i in range(len(program)):
        # always pick the colour that is furthest away
        best_colour = ""
        best_distance = 0
        for colour in counts:
            if counts[colour] > 0:
                distance = get_distance(position, colour)
                if distance > best_distance:
                    best_distance = distance
                    best_colour = colour

        counts[best_colour] -= 1
        total = total + best_distance
        position = (position + best_distance) % 6
    return total


# main program
file = open("input_DAY2.txt", "r")
program = file.read().strip()
file.close()

print("Day 2 - Part 1 Distance:", part1(program))
print("Day 2 - Part 2 Maximum Distance:", part2(program))
