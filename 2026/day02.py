data = str(open("day02_input.txt").read().strip().split("\n")[0])

program = []
for i in range(len(data)):
    program.append(data[i])

print(program)

pattern = ""
for i in range(len(program)):
    pattern += "roygbv"

position = program[0]
counter = 0
"""
for i in range(len(pattern)):
    for p in program:
        
        print(f"i: {i}, p: {p}, pattern[i]: {pattern[i]}, counter: {counter}")
        if p == pattern[i]:
            print("-")
            position = pattern[i]
            i += counter
            break
    counter += 1
"""
for p in program:
    for i in range(len(pattern)):
        print(f"i: {i}, p: {p}, pattern[i]: {pattern[i]}, counter: {counter}")
        if p == pattern[i] and i != 0:
            print("-")
            counter += i
            pattern = pattern[i:]
            break
        
def count(program: list[str], w: str):
    count = 0
    for p in program:
        if p == w:
            count +=1
    return count

print(counter)
# r o y g b v r o y g b v r o y g b v     rrbbyy vrvbvg -> rvvvgb roybvroygbroygbv -> rrrvvvbbbgggyyyooo
better = ((count(program, "r")+1) * 6 + 5) + (count(program, "v") * 6 + 5) +(count(program, "b") * 5 + 5) + (count(program, "g") * 6 + 5) + (count(program, "y") * 6 + 5) + (count(program, "o") * 6)
better2 = (count(program, "r")*"r" + count(program, "v")*"v" + count(program, "b")*"b" + count(program, "g") * "g" + count(program, "y")*"y" + count(program, "o")*"o")

pattern = ""
for i in range(len(program)):
    pattern += "roygbv"

program = []
for i in range(len(better2)):
    program.append(better2[i])

counter = 0
for p in program:
    for i in range(len(pattern)):
        print(f"i: {i}, p: {p}, pattern[i]: {pattern[i]}, counter: {counter}")
        if p == pattern[i] and i != 0:
            print("-")
            counter += i
            pattern = pattern[i:]
            break

print(program)
print(f"Part2: {counter}")
