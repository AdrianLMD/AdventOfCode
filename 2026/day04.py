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

def shift_shape(line: str):
    for i in range(1, len(line) + 1):
        partial = []
        for j in range(i):
            partial.append(line[j::i])
        print(j, partial)

        all_ok = True
        for  k in partial:
            if count_different_colors(str(k)) > 1:
                all_ok = False
                break
        if all_ok:
            return partial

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


def valid_pattern(partial: list[str]) -> str | None:
    pattern = ""
    for i in range(len(partial[0])):
        color = check_columns(partial, i)
        if color is None:
            return None
        pattern += color
    return  pattern
 

def count_different_colors(line: str) -> int:
    seen_colors = []
    for i in range(len(line)):
        if line[i] != "?" and line[i] not in seen_colors:
            seen_colors.append(line[i])

    print(f"    {line}: {len(seen_colors)}")
    return len(seen_colors)

def check_repeating(line: str) -> str:
    pattern = ""
    for i in range(len(line)):
        pattern += line[i]
        if str(pattern) == line[(len(pattern)):(len(pattern))* 2]:
            return pattern
    return pattern

def find_pattern(barcode: str) -> str | None:
    for width in range(1, len(barcode) + 1):
        rows = create_rows(barcode, width)
        pattern = valid_pattern(rows)
        print(f"{width}, {rows} -> {pattern}")
        if pattern is not None:
            return pattern

def replace_q_marks(pattern: str) -> str:
    color = get_likely_color(pattern)
    pattern_as_list = list(pattern)
    for i in range(len(pattern)):
        if pattern[i] == "?":
            pattern_as_list[i] = color
    return "".join(pattern_as_list)

#print(replace_q_marks(find_pattern(data[2])))

final_sum = 0
for barcode in data:
    final_sum += len(replace_q_marks(find_pattern(barcode)))

print(final_sum)

def remove_newlines(codes: list[str]) -> str:
    big_barcode = ""
    for c in codes:
        big_barcode += c
    return big_barcode

print(len(replace_q_marks(find_pattern(remove_newlines(data)))))

#print(count_different_colors(data[2]))
#print(check_repeating(data[2]))
#print(get_likely_color(data[2]))
#print(shift_shape(data[2]))
#find_pattern(data[2])

