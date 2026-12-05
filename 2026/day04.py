data = open("day04_input.txt").read().strip().split("\n")

def create_rows(barcode: str, width: int) -> list[str]:
    rows = []
    for i in range(0, len(barcode), width):
        rows.append(barcode[i: i + width])
    return rows

def check_columns(rows: list[str], i: int) -> str | None:
    current_color = "?"
    for row in rows:
        if i >= len(row):
            continue
        symbol = row[i]
        if symbol == "?":
            continue
        if current_color == "?":
            current_color = symbol
        elif symbol != current_color:
            return None
    return current_color

"""
def get_likely_color(line: str) -> str:
    all_colours = []
    max = line[0]
    for i in range(len(line)):
        if line[i] != all_colours and line[i] != "?":
            all_colours.append(line[i])
    for c in all_colours:
        if all_colours.count(c) > all_colours.count(max):
            max = c
    if max == "?":
        max = "v"
    return max
"""

def any_color(pattern: str) -> str:
    for i in range(len(pattern)):
        if pattern[i] != "?":
            return pattern[i]
    return "r"

def valid_pattern(partial: list[str]) -> str | None:
    pattern = ""
    for i in range(len(partial[0])):
        color = check_columns(partial, i)
        if color is None:
            return None
        pattern += color
    return  pattern

def find_pattern(barcode: str) -> str | None:
    for width in range(1, len(barcode) + 1):
        rows = create_rows(barcode, width)
        pattern = valid_pattern(rows)
        if pattern is not None:
            return pattern

def replace_q_marks(pattern: str) -> str:
    color = any_color(pattern)
    pattern_as_list = list(pattern)
    for i in range(len(pattern)):
        if pattern[i] == "?":
            pattern_as_list[i] = color
    return "".join(pattern_as_list)



final_sum = 0
for barcode in data:
    final_sum += len(replace_q_marks(find_pattern(barcode)))

print(f"Day04_Part1: {final_sum}")

def remove_newlines(codes: list[str]) -> str:
    big_barcode = ""
    for c in codes:
        big_barcode += c
    return big_barcode

print(f"Day04_Part2: {len(replace_q_marks(find_pattern(remove_newlines(data))))}")

