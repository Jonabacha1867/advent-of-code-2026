# Advent of Code - Day 9

# which directions each pipe connects to
PIPES = {
    "|": "UD",
    "-": "LR",
    "F": "DR",
    "7": "DL",
    "L": "UR",
    "J": "UL"
}
COSTS = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
MOVES = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
OPPOSITE = {"U": "D", "D": "U", "L": "R", "R": "L"}


def get_options(options, r, c):
    # gets the possible pipes for a square, off the grid counts as empty
    if (r, c) in options:
        return options[(r, c)]
    return ""


def remove_options(options, to_check):
    # Keeps removing pipes that can't join up with the squares next to them
    # until nothing else changes. to_check is used as a stack.
    # Returns False if a square ends up with no possible pipes.
    while len(to_check) > 0:
        r, c = to_check.pop()
        if (r, c) not in options:
            continue

        possible = options[(r, c)]
        for direction in MOVES:
            dr, dc = MOVES[direction]
            neighbour = get_options(options, r + dr, c + dc)

            # see if the neighbour can connect to this square, and if it can not connect
            can_join = False
            can_not_join = False
            if neighbour == "":
                can_not_join = True
            for pipe in neighbour:
                if OPPOSITE[direction] in PIPES[pipe]:
                    can_join = True
                else:
                    can_not_join = True

            # only keep the pipes that match
            keep = ""
            for pipe in possible:
                if direction in PIPES[pipe]:
                    if can_join:
                        keep = keep + pipe
                elif can_not_join:
                    keep = keep + pipe
            possible = keep

        if possible == "":
            return False

        if possible != options[(r, c)]:
            # this square changed so the ones next to it need checking again
            options[(r, c)] = possible
            for direction in MOVES:
                dr, dc = MOVES[direction]
                to_check.append((r + dr, c + dc))

    return True


def loop_length(options, start):
    # follows the pipes from a square to see if they make a loop
    # returns 0 if it reaches a square that isn't known yet
    position = start
    direction = PIPES[options[start]][0]
    length = 0
    while len(options[position]) == 1:
        dr, dc = MOVES[direction]
        position = (position[0] + dr, position[1] + dc)
        length += 1
        if position == start:
            return length

        # leave through the end of the pipe we didn't come in from
        came_from = OPPOSITE[direction]
        if len(options[position]) == 1:
            direction = PIPES[options[position]].replace(came_from, "")
    return 0


def get_neighbours(square):
    neighbours = []
    for direction in MOVES:
        dr, dc = MOVES[direction]
        neighbours.append((square[0] + dr, square[1] + dc))
    return neighbours


def try_pipe(options, square, pipe):
    # puts a pipe in a square to see if it goes wrong
    # uses a copy so that the real options don't get changed
    test = options.copy()
    test[square] = pipe
    if not remove_options(test, get_neighbours(square)):
        return False

    # there should only be one loop, so a loop that misses squares is wrong
    length = loop_length(test, square)
    if length > 0 and length < len(options):
        return False
    return True


def solve(options):
    # keep trying every pipe in the unknown squares and get rid of any that
    # don't work, until going through all the squares doesn't change anything
    changed = True
    while changed:
        changed = False
        for square in options:
            if len(options[square]) > 1:
                for pipe in options[square]:
                    if not try_pipe(options, square, pipe):
                        options[square] = options[square].replace(pipe, "")
                        remove_options(options, get_neighbours(square))
                        changed = True


def print_time(options):
    # adds up the cost of all the squares where the pipe is definitely known
    total = 0
    for r, c in options:
        possible = options[(r, c)]
        if len(possible) == 1:
            total = total + COSTS[possible] * (1 + r + 1000 * c)
    return total


# main program
grid = []
file = open("input_DAY9.txt", "r")
for line in file:
    line = line.strip()
    if line != "":
        grid.append(line)
file.close()

# dictionary of the pipes that each square could be
options = {}
for r in range(len(grid)):
    for c in range(len(grid[r])):
        if grid[r][c] == ".":
            options[(r, c)] = "|-F7LJ"
        elif grid[r][c] != "#":
            options[(r, c)] = grid[r][c]

remove_options(options, list(options))
print("Part 1:", print_time(options))

solve(options)
print("Part 2:", print_time(options))
