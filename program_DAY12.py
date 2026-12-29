# Advent of Code - Day 12
import heapq

MOVES = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
OPPOSITE = {"U": "D", "D": "U", "L": "R", "R": "L"}

# A door is stored as (side, number), so ("L", 3) is the 4th one down on the left.
# The distances for a room are a dictionary of dictionaries, so
# distances[door1][door2] is the shortest path between the two doors.


def read_rooms(filename):
    # each room has a grid of letters and then a grid of # and .
    letter_grids = {}
    wall_grids = {}
    name = ""
    file = open(filename, "r")
    for line in file:
        line = line.strip()
        if line.startswith("Room"):
            name = line.split('"')[1]
            letter_grids[name] = []
            wall_grids[name] = []
        elif "#" in line or "." in line:
            wall_grids[name].append(line)
        elif line != "":
            letter_grids[name].append(line)
    file.close()
    return letter_grids, wall_grids


def in_grid(r, c, size):
    return r >= 0 and r < size and c >= 0 and c < size


def normal_distances(grid):
    # finds the distances between the doors of a normal room (# and .)
    size = len(grid)

    # the doors are any gaps round the outside
    doors = {}
    for i in range(size):
        if grid[0][i] == ".":
            doors[("U", i)] = (0, i)
        if grid[size - 1][i] == ".":
            doors[("D", i)] = (size - 1, i)
        if grid[i][0] == ".":
            doors[("L", i)] = (i, 0)
        if grid[i][size - 1] == ".":
            doors[("R", i)] = (i, size - 1)

    distances = {}
    for door in doors:
        # breadth first search from this door
        start = doors[door]
        visited = {start: 0}
        queue = [start]
        while len(queue) > 0:
            r, c = queue.pop(0)
            for side in MOVES:
                new_r = r + MOVES[side][0]
                new_c = c + MOVES[side][1]
                if in_grid(new_r, new_c, size) and grid[new_r][new_c] == ".":
                    if (new_r, new_c) not in visited:
                        visited[(new_r, new_c)] = visited[(r, c)] + 1
                        queue.append((new_r, new_c))

        # every room only has one door on each side so just number them 0
        distances[(door[0], 0)] = {}
        for other in doors:
            if other != door and doors[other] in visited:
                distances[(door[0], 0)][(other[0], 0)] = visited[doors[other]]
    return distances


def dijkstra(grid, rooms, start):
    # shortest path from start to every other door inside the big room
    # each node is (row, column, side, number)
    size = len(grid)
    distances = {start: 0}
    queue = [(0, start)]
    while len(queue) > 0:
        distance, node = heapq.heappop(queue)
        if distance > distances[node]:
            continue    # already found a quicker way here
        r, c, side, number = node

        # can walk through this small room to one of its other doors
        neighbours = []
        room = rooms[grid[r][c]]
        for other in room[(side, number)]:
            neighbours.append(((r, c, other[0], other[1]), room[(side, number)][other]))

        # or can step through the door into the next room (if the doors line up)
        new_r = r + MOVES[side][0]
        new_c = c + MOVES[side][1]
        if in_grid(new_r, new_c, size):
            if (OPPOSITE[side], number) in rooms[grid[new_r][new_c]]:
                neighbours.append(((new_r, new_c, OPPOSITE[side], number), 1))

        for neighbour, length in neighbours:
            new_distance = distance + length
            if neighbour not in distances or new_distance < distances[neighbour]:
                distances[neighbour] = new_distance
                heapq.heappush(queue, (new_distance, neighbour))
    return distances


def expand_room(grid, rooms, room_width):
    # works out the door distances for a big room made out of smaller rooms
    # rooms is the distances for all the small rooms and room_width is
    # how wide each one is
    size = len(grid)

    # find all the doors round the outside of the big room
    outside = {}
    for r in range(size):
        for c in range(size):
            for side, number in rooms[grid[r][c]]:
                if not in_grid(r + MOVES[side][0], c + MOVES[side][1], size):
                    if side == "U" or side == "D":
                        new_number = c * room_width + number
                    else:
                        new_number = r * room_width + number
                    outside[(r, c, side, number)] = (side, new_number)

    result = {}
    for start in outside:
        distances = dijkstra(grid, rooms, start)
        reached = {}
        for node in outside:
            if node != start and node in distances:
                reached[outside[node]] = distances[node]
        # ignore doors that don't lead anywhere
        if len(reached) > 0:
            result[outside[start]] = reached
    return result


# main program
letter_grids, wall_grids = read_rooms("input_DAY12.txt")

# start with the normal rooms
rooms = {}
for name in wall_grids:
    rooms[name] = normal_distances(wall_grids[name])

# The full maze is far too big to store, but I only need the distances between
# the doors, so work those out for each size of room and use them for the next
size = len(letter_grids["T"])
room_width = 1
for i in range(9):    # the letters in the first grid and then 8 expansions
    new_rooms = {}
    for name in letter_grids:
        new_rooms[name] = expand_room(letter_grids[name], rooms, room_width)
    rooms = new_rooms
    room_width = room_width * size

# shortest way from the left side to the right side of room T
shortest = None
for door in rooms["T"]:
    if door[0] == "L":
        for other in rooms["T"][door]:
            if other[0] == "R":
                distance = rooms["T"][door][other]
                if shortest == None or distance < shortest:
                    shortest = distance
print(shortest)
