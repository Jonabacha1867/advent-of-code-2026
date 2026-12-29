# Advent of Code - Day 11


def read_instruction(line):
    # splits a line into [type, number, sign, limit]
    # e.g. acc = acc + 5 if acc < 10   ->  ["add", 5, "<", 10]
    #      acc = 7 - acc               ->  ["subtract", 7, "", 0]
    parts = line.split()
    if parts[2] == "acc":
        kind = "add"
        number = int(parts[4])
    else:
        kind = "subtract"
        number = int(parts[2])

    sign = ""
    limit = 0
    if len(parts) > 5:
        sign = parts[7]
        limit = int(parts[8])
    return [kind, number, sign, limit]


def part1(instructions, acc):
    # just run the program normally
    for kind, number, sign, limit in instructions:
        run = True
        if sign == "<" and acc >= limit:
            run = False
        if sign == ">" and acc <= limit:
            run = False

        if run:
            if kind == "add":
                acc = acc + number
            else:
                acc = number - acc
    return acc


def join_ranges(ranges):
    # joins together any ranges that overlap so nothing is counted twice
    ranges.sort()
    joined = []
    for low, high in ranges:
        if len(joined) > 0 and low <= joined[-1][1] + 1:
            if high > joined[-1][1]:
                joined[-1][1] = high
        else:
            joined.append([low, high])
    return joined


def part2(instructions, target):
    # start with the answer and go backwards through the program
    # there are too many possible numbers to store them all, so store
    # ranges of numbers as [lowest, highest]
    ranges = [[target, target]]

    for kind, number, sign, limit in reversed(instructions):
        new_ranges = []
        for low, high in ranges:
            # what acc was before, if the instruction ran
            if kind == "add":
                before_low = low - number
                before_high = high - number
            else:
                before_low = number - high
                before_high = number - low

            # what acc was before, if the instruction was skipped (no change)
            skip_low = low
            skip_high = high

            # cut the ranges down so they fit the condition
            if sign == "<":
                before_high = min(before_high, limit - 1)
                skip_low = max(skip_low, limit)
            elif sign == ">":
                before_low = max(before_low, limit + 1)
                skip_high = min(skip_high, limit)

            if before_low <= before_high:
                new_ranges.append([before_low, before_high])
            if sign != "" and skip_low <= skip_high:
                new_ranges.append([skip_low, skip_high])

        ranges = join_ranges(new_ranges)

    total = 0
    for low, high in ranges:
        total = total + (high - low + 1)
    return total


# main program
instructions = []
file = open("input_DAY11.txt", "r")
for line in file:
    line = line.strip()
    if line != "":
        instructions.append(read_instruction(line))
file.close()

print("Part 1:", part1(instructions, 2026))
print("Part 2:", part2(instructions, 2026))
