def parse_cords(text: str) -> tuple[int, int]:
    x, y = text.split(",")
    return int(x), int(y)

rules = {}
with open("day07_input.txt") as f:
    for row in f:
        content = row.split()

        #print(content)
        if not content:
            # an empty line at the end of the input broke it lol
            continue

        name = content[0]
        if content[2] == "at":
            x, y = parse_cords(content[3])
            rules[name] = ("at", x, y)
        elif content[2] == "between":
            rules[name] = ("between", content[3], content[5])
        else:
            dx, dy = parse_cords(content[2])
            rules[name] = ("offset", dx, dy, content[4])

def find_cord(start: str) -> tuple[int, int]:
    for r in rules:
    
        if r == start:
            if rules[r][0] == "at":

                return rules[r][1], rules[r][2]
            
            elif rules[r][0] == "offset":
                dx, dy = find_cord(rules[r][3])
                
                return int(dx + rules[r][1]), int(dy + rules[r][2])
            
            elif rules[r][0] == "between":
                dx, dy = find_cord(rules[r][1])
                cx, cy = find_cord(rules[r][2])
                
                return int((dx + cx) // 2), int((dy + cy) // 2)

print(find_cord("SHOVEL"))
