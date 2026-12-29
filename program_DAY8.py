# Advent of Code - Day 8
import math


def get_char(seed, position):
    # The full string is far too long to actually make, so instead this works
    # backwards to find which letter of the seed the position was copied from.
    # Step n adds n characters on the end, and character k of step n
    # is a copy of the one at position 2n - k. (positions start from 1)
    while position > len(seed):
        extra = position - len(seed)

        # find which step added this position (rearranged from n(n+1)/2)
        n = (math.isqrt(8 * extra - 7) + 1) // 2

        # find how far through that step it is
        length_before = len(seed) + n * (n - 1) // 2
        k = position - length_before

        position = 2 * n - k

    return seed[position - 1]


def get_password(seed, start, length):
    password = ""
    for i in range(start, start + length):
        password = password + get_char(seed, i)
    return password


# test with the examples from the question
if get_password("abcde", 60, 8) != "dceacbed":
    print("Example 1 is wrong")
if get_password("abcde", 100000000000060, 8) != "edebcaac":
    print("Example 2 is wrong")

# read the input, each line is in the form name: value
values = []
file = open("input_DAY8.txt", "r")
for line in file:
    if ":" in line:
        values.append(line.split(":")[1].strip())
file.close()

seed = values[0]
start = int(values[1])
length = int(values[2])

print("Using seed='" + seed + "', start=" + str(start) + ", length=" + str(length))
print("Part 1:", get_password(seed, start, length))
print("Part 2:", get_password(seed, start + 100000000000000, length))
