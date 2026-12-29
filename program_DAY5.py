# Advent of Code - Day 5

MAX_NUMBER = 9999   # biggest number that fits on the calculator


def press_button(number, button):
    if button == "oct":
        new_number = int(oct(number)[2:])    # [2:] gets rid of the 0o at the start
    elif button == "bksp":
        new_number = number // 10
    elif "->" in button:
        parts = button.split("->")
        text = str(number).replace(parts[0], parts[1])
        if text == "":
            new_number = 0
        else:
            new_number = int(text)
    elif button[0] == "*":
        new_number = number * int(button[1:])
    elif button[0] == "/":
        new_number = number // int(button[1:])
    else:
        # normal digit so it goes on the end
        new_number = int(str(number) + button)

    if new_number > MAX_NUMBER:
        return number    # doesn't fit so nothing happens
    return new_number


def find_numbers(buttons, max_presses):
    # breadth first search starting from 0
    # goes up one button press at a time, max_presses of -1 means no limit
    found = {0}
    current = [0]
    presses = 0

    while len(current) > 0 and presses != max_presses:
        next_numbers = []
        for number in current:
            for button in buttons:
                new_number = press_button(number, button)
                if new_number not in found:
                    found.add(new_number)
                    next_numbers.append(new_number)
        current = next_numbers
        presses += 1

    return found


# main program
file = open("input_DAY5.txt", "r")
text = file.read()
file.close()

buttons = []
for item in text.split():
    buttons.append(item.strip("[]"))

numbers = find_numbers(buttons, 3)
print("Part 1 - Count: " + str(len(numbers)) + ", Sum: " + str(sum(numbers)))

numbers = find_numbers(buttons, -1)
print("Part 2 - Count: " + str(len(numbers)) + ", Sum: " + str(sum(numbers)))
