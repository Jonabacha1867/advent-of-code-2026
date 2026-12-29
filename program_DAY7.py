# Advent of Code - Day 7
from fractions import Fraction    # so there are no rounding errors


def read_equation(line):
    # turns a line into [names, x, y] where names is a dictionary of how many
    # of each place there are, and x and y are what they add up to
    # e.g. "A is +1,-2 from B" means A - B = (1, -2)
    #      "A is between B and C" means 2A - B - C = (0, 0)
    parts = line.split()
    names = {}
    x = 0
    y = 0

    if parts[2] == "between":
        names[parts[0]] = 2
        for name in [parts[3], parts[5]]:
            names[name] = names.get(name, 0) - 1
    elif parts[2] == "at":
        names[parts[0]] = 1
        x, y = parts[3].split(",")
    else:
        names[parts[0]] = 1
        names[parts[4]] = names.get(parts[4], 0) - 1
        x, y = parts[2].split(",")

    return [names, Fraction(x), Fraction(y)]


def subtract_equation(equation, other, name):
    # takes away a multiple of the other equation so that name cancels out
    # (same as solving simultaneous equations by elimination)
    multiple = Fraction(equation[0][name]) / other[0][name]
    for n in other[0]:
        new_value = equation[0].get(n, 0) - multiple * other[0][n]
        if new_value == 0:
            equation[0].pop(n, None)
        else:
            equation[0][n] = new_value
    equation[1] = equation[1] - multiple * other[1]
    equation[2] = equation[2] - multiple * other[2]


def solve(equations):
    # go through each equation and cancel out all the places that already
    # have their own equation, then use what's left for a new place
    solved = {}
    for equation in equations:
        for name in list(equation[0]):
            if name in solved:
                subtract_equation(equation, solved[name], name)

        if len(equation[0]) > 0:
            new_name = list(equation[0])[0]
            # cancel the new place out of all the earlier equations
            for name in solved:
                if new_name in solved[name][0]:
                    subtract_equation(solved[name], equation, new_name)
            solved[new_name] = equation

    # an equation with only one place left in it gives the answer
    locations = {}
    for name in solved:
        names, x, y = solved[name]
        if len(names) == 1:
            locations[name] = (x / names[name], y / names[name])
    return locations


# main program
equations = []
file = open("input_DAY7.txt", "r")
for line in file:
    line = line.strip()
    if line != "":
        equations.append(read_equation(line))
file.close()

locations = solve(equations)

x, y = locations["SHOVEL"]
print("Part 1 (SHOVEL): " + str(x) + "," + str(y))
x, y = locations["X"]
print("Part 2 (X): " + str(x) + "," + str(y))
