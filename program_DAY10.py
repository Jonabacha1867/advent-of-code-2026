# Advent of Code - Day 10
import heapq

DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]    # up, down, left, right


def move_robots(grid, robots, dr, dc):
    # robots is a sorted tuple of positions
    # the robots at the front have to move first so they don't block the
    # ones behind, so for down and right go through them backwards
    order = list(robots)
    if dr == 1 or dc == 1:
        order.reverse()

    taken = set(robots)
    for r, c in order:
        new_r = r + dr
        new_c = c + dc
        # there is a wall all the way round so it can't go off the grid
        if grid[new_r][new_c] != "#" and (new_r, new_c) not in taken:
            taken.remove((r, c))
            taken.add((new_r, new_c))

    return tuple(sorted(taken))


def shelter_distances(grid):
    # breadth first search from the shelters to get how far every
    # square is from its nearest shelter
    distances = {}
    queue = []
    for r in range(len(grid)):
        for c in range(len(grid[r])):
            if grid[r][c] == "S":
                distances[(r, c)] = 0
                queue.append((r, c))

    pointer = 0
    while pointer < len(queue):
        r, c = queue[pointer]
        pointer += 1
        for dr, dc in DIRECTIONS:
            new = (r + dr, c + dc)
            if grid[new[0]][new[1]] != "#" and new not in distances:
                distances[new] = distances[(r, c)] + 1
                queue.append(new)
    return distances


def furthest_robot(distances, robots):
    # the heuristic for A* - it will take at least this many moves
    # this is 0 when all the robots are in shelters
    furthest = 0
    for robot in robots:
        if distances[robot] > furthest:
            furthest = distances[robot]
    return furthest


def fewest_moves(grid):
    robots = []
    for r in range(len(grid)):
        for c in range(len(grid[r])):
            if grid[r][c] == "@":
                robots.append((r, c))
    start = tuple(robots)
    distances = shelter_distances(grid)

    # A* search, where each state is the positions of all the robots
    # (tried a normal breadth first search but it was way too slow)
    # queue stores (moves + heuristic, moves, robots)
    best = {start: 0}
    queue = [(furthest_robot(distances, start), 0, start)]

    while len(queue) > 0:
        estimate, moves, robots = heapq.heappop(queue)
        if estimate == moves:
            return moves    # heuristic is 0 so they are all in shelters

        for dr, dc in DIRECTIONS:
            new_robots = move_robots(grid, robots, dr, dc)
            if new_robots not in best or moves + 1 < best[new_robots]:
                best[new_robots] = moves + 1
                new_estimate = moves + 1 + furthest_robot(distances, new_robots)
                heapq.heappush(queue, (new_estimate, moves + 1, new_robots))

    print("No solution found")
    return 0


# main program
file = open("input_DAY10.txt", "r")
text = file.read().strip()
file.close()

# the regions are separated by blank lines
answer = 1
for region in text.split("\n\n"):
    answer = answer * fewest_moves(region.split("\n"))
print(answer)
