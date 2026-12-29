# Advent of Code - Day 6


def add_link(graph, a, b):
    if a not in graph:
        graph[a] = []
    if b not in graph[a]:
        graph[a].append(b)


def make_graph(lines):
    # dictionary of each light and a list of the lights next to it
    graph = {}
    for line in lines:
        parts = line.split("-")
        light = int(parts[0])
        for item in parts[1].split(","):
            other = int(item)
            add_link(graph, light, other)
            add_link(graph, other, light)
    return graph


def follow_edge(graph, corner, second, size):
    # goes along the outside of the grid starting from a corner
    # lights on the edge have less than 4 neighbours
    edge = [corner, second]
    while len(edge) < size:
        for light in graph[edge[-1]]:
            if light not in edge and len(graph[light]) < 4:
                edge.append(light)
                break
    return edge


def build_grid(graph):
    size = int(len(graph) ** 0.5)

    # corners are the only lights with 2 neighbours
    corners = []
    for light in graph:
        if len(graph[light]) == 2:
            corners.append(light)
    corner = min(corners)

    # get the top row and left column first
    top = follow_edge(graph, corner, min(graph[corner]), size)
    left = follow_edge(graph, corner, max(graph[corner]), size)

    grid = [top]
    for r in range(1, size):
        row = [left[r]]
        for c in range(1, size):
            # the next light has to be joined to the one above and the one
            # to the left, but not be the one diagonally up and left
            above = grid[r - 1][c]
            diagonal = grid[r - 1][c - 1]
            for light in graph[above]:
                if light in graph[row[c - 1]] and light != diagonal:
                    row.append(light)
                    break
        grid.append(row)
    return grid


def transform(position, swap, flip_x, flip_y):
    # rotates / reflects a position
    x = position[0]
    y = position[1]
    if swap:
        x, y = y, x
    return x * flip_x, y * flip_y


def find_position(grid, target):
    # save where every light is in my grid
    positions = {}
    for r in range(len(grid)):
        for c in range(len(grid)):
            positions[grid[r][c]] = (r, c)

    # the real positions given in the question
    known = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

    # my grid could be any way round so try all 8 possibilities
    for swap in [False, True]:
        for flip_x in [1, -1]:
            for flip_y in [1, -1]:
                # use light 1 to work out how far the grid needs to move
                x, y = transform(positions[1], swap, flip_x, flip_y)
                move_x = known[1][0] - x
                move_y = known[1][1] - y

                # check all the known lights end up in the right place
                correct = True
                for light in known:
                    x, y = transform(positions[light], swap, flip_x, flip_y)
                    if (x + move_x, y + move_y) != known[light]:
                        correct = False

                if correct:
                    x, y = transform(positions[target], swap, flip_x, flip_y)
                    return str(x + move_x) + "," + str(y + move_y)

    return "not found"


# main program
lines = []
file = open("input_DAY6.txt", "r", encoding="utf-8-sig")
for line in file:
    line = line.strip()
    if line != "":
        lines.append(line)
file.close()

grid = build_grid(make_graph(lines))
middle = len(grid) // 2
print(grid[middle][middle])
print(find_position(grid, 2026))
