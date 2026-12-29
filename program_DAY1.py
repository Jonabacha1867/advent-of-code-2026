# Advent of Code - Day 1

# read all the IDs into a list
ids = []
file = open("input_DAY1.txt", "r")
for line in file:
    line = line.strip()
    if line != "":
        ids.append(int(line))
file.close()

# count how many times each ID appears using a dictionary
counts = {}
for num in ids:
    if num in counts:
        counts[num] = counts[num] + 1
    else:
        counts[num] = 1


# Part 1 - three most common
most_common = []
for i in range(3):
    best = None
    for num in counts:
        if num not in most_common:
            if best == None or counts[num] > counts[best]:
                best = num
    most_common.append(best)

product = most_common[0] * most_common[1] * most_common[2]
print("The three most common IDs are:", most_common)
print("Multiplying them together gives:", product)


# Part 2 - three least common (if there is a tie the smaller ID goes first)
least_common = []
for i in range(3):
    best = None
    for num in sorted(counts):
        if num not in least_common:
            if best == None or counts[num] < counts[best]:
                best = num
    least_common.append(best)

product = least_common[0] * least_common[1] * least_common[2]
print("The three least common IDs are:", least_common)
print("Multiplying them together gives:", product)
