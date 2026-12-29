# Advent of Code - Day 3

grid = []
file = open("input_DAY3.txt", "r")
for line in file:
    line = line.strip()
    if line != "":
        grid.append(line)
file.close()

rows = len(grid)
cols = len(grid[0])

# store the position of every tree
trees = []
for r in range(rows):
    for c in range(cols):
        if grid[r][c] == "#":
            trees.append((r, c))

# checking if something is in a set is a lot quicker than in a list
tree_set = set(trees)


# Part 1 - squares that line up with the grid
# treat each tree as the top left corner and try every size
squares = 0
for r, c in trees:
    size = 1
    while r + size < rows and c + size < cols:
        top_right = (r, c + size)
        bottom_left = (r + size, c)
        bottom_right = (r + size, c + size)
        if top_right in tree_set and bottom_left in tree_set and bottom_right in tree_set:
            squares += 1
        size += 1

print("Day 3 - Part 1 Squares:", squares)


# Part 2 - squares at any angle
# take each pair of trees as one side of a square, then turn that side
# by 90 degrees to work out where the other two corners would be
squares = 0
for i in range(len(trees)):
    r1, c1 = trees[i]
    for j in range(i + 1, len(trees)):
        r2, c2 = trees[j]
        dr = r2 - r1
        dc = c2 - c1

        # square on one side of the line
        if (r1 - dc, c1 + dr) in tree_set and (r2 - dc, c2 + dr) in tree_set:
            squares += 1
        # square on the other side of the line
        if (r1 + dc, c1 - dr) in tree_set and (r2 + dc, c2 - dr) in tree_set:
            squares += 1

# each square gets counted 4 times (once for each side)
squares = squares // 4
print("Day 3 - Part 2 Squares:", squares)
