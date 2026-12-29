# Advent of Code - Day 4


def pattern_works(barcode, length):
    # checks if the barcode could be a pattern of this length repeated
    # ? means unknown so it can match anything
    pattern = ["?"] * length
    for i in range(len(barcode)):
        char = barcode[i]
        if char != "?":
            position = i % length
            if pattern[position] == "?":
                pattern[position] = char
            elif pattern[position] != char:
                return False
    return True


def shortest_pattern(barcode):
    # try every length starting from 1 until one works
    length = 1
    while not pattern_works(barcode, length):
        length += 1
    return length


# main program
barcodes = []
file = open("input_DAY4.txt", "r")
for line in file:
    line = line.strip()
    if line != "":
        barcodes.append(line)
file.close()

# Part 1 - each line is its own barcode
total = 0
for barcode in barcodes:
    total = total + shortest_pattern(barcode)
print("Day 4 Total Instructions:", total)

# Part 2 - all the lines joined into one big barcode
big_barcode = ""
for barcode in barcodes:
    big_barcode = big_barcode + barcode
print("Day 4 Part 2 Fewest Instructions:", shortest_pattern(big_barcode))
