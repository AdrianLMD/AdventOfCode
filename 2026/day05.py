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

display = 0
possibilities = []
index_rotation = [
    "ijk", "ikj",
    "jik", "jki",
    "kij", "kji"
]

def press_button(display: int, button: int) -> int:
    match button:
        case 0:
            display = backspace(display)
        case 1:
            display = replace_num(display, 0, 3)
        case 2:
            display = times(display, 6)
        case 3:
            display = appendition(display, 7)
        case 4: 
            display = to_octal(display)
        case 5:
            display = times(display, 8)
        case 6:
            display = appendition(display, 1)
        case 7:
            display = replace_num(display, 1, 9)
        case 8:
            display = divide(display, 2)
        case _:
            display = display
    return display


for i in range(0, 10):
    for j in range(0, 10):
        for k in range(0, 10):
            for l in index_rotation:
                match l[0]:
                    case "i":
                        display = press_button(display, i)
                    case "j":
                        display = press_button(display, j)
                    case "k":
                        display = press_button(display, k)
                match l[1]:
                    case "i":
                        display = press_button(display, i)
                    case "j":
                        display = press_button(display, j)
                    case "k":
                        display = press_button(display, k)
                match l[2]:
                    case "i":
                        display = press_button(display, i)
                    case "j":
                        display = press_button(display, j)
                    case "k":
                        display = press_button(display, k)
                #print(f"Display: {display} using {i}, {j}, {k}")
                possibilities.append(display)
                display = 0


print(sum(set(possibilities)))
#print(backspace(123))
#print(replace_num(101, 1, 8))
#print(appendition(3, 3))
#print(to_octal(123))
#print(divide(1, 2))

