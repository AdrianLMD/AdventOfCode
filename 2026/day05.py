def backspace(number: int) -> int:
    number_string = str(number)
    if len(number_string) == 1:
        return 0
    else:
        return int(number_string[:-1])

def replace_num(number: int, candidate: int, replacement: int) -> int:
    number_string = str(number)
    number_list = list(number_string)

    for i in range(len(number_list)):
        if number_list[i] == str(candidate):
            number_list[i]  = str(replacement)

    number_string = "".join(number_list)
    return int(number_string)

def times(number: int, multiplicator: int) -> int:
    return number * multiplicator

def divide(number: int, divisor: int) -> int:
    return number // divisor

def appendition(number: int, appenditure: int) -> int:
    number_string = str(number)
    number_string += str(appenditure)
    return int(number_string)

def to_octal(number: int) -> int:
    return int(oct(number)[2:])

def press_button(value: int, button: int) -> int:
    match button:
        case 0:
            value = backspace(value)
        case 1:
            value = replace_num(value, 0, 3)
        case 2:
            value = times(value, 6)
        case 3:
            value = appendition(value, 7)
        case 4: 
            value = to_octal(value)
        case 5:
            value = times(value, 8)
        case 6:
            value = appendition(value, 1)
        case 7:
            value = replace_num(value, 1, 9)
        case 8:
            value = divide(value, 2)
        case _:
            value = value
    return value

def part1() -> list[int]:
    possible_values = [0]
    for i in range(3):
        next_values = []
        for value in possible_values:
            for button in range(10):
                next_value = press_button(value, button)
                next_values.append(next_value)
        possible_values = next_values
    return possible_values

def part2() -> list[int]:
    reached_numbers = [0]
    stack = [0]
    while stack:
        n = stack.pop()
        for i in range(10):
            tmp = press_button(n, i)

            if tmp <= 9999 and tmp not in reached_numbers:
                reached_numbers.append(tmp)
                stack.append(tmp)
    return reached_numbers

print(f"Day05_Part1: {sum(set(part1()))}")
print(f"Day05_Part2: {sum(set(part2()))}")
