#data = str(open("day02_input_test.txt").read().strip().split("\n")[0])
data = str(open("day02_input.txt").read().strip().split("\n")[0])


program = []
for i in range(len(data)):
    program.append(data[i])

pattern = ""
for i in range(len(program)):
    pattern += "roygbv"

def total_distance(pattern: str, program: list[str]) -> int:
    counter = 0

    for p in program:
        for i in range(len(pattern)):
            if p == pattern[i] and i != 0:
                counter += i
                pattern = pattern[i:]
                break

    return counter
        
def count(program: list[str], w: str):
    count = 0
    for p in program:
        if p == w:
            count +=1
    return count

sorted_program_as_string = (
    count(program, "r") * "r" + 
    count(program, "v") * "v" + 
    count(program, "b") * "b" + 
    count(program, "g") * "g" + 
    count(program, "y") * "y" + 
    count(program, "o") * "o"
    )

sorted_program = []
for i in range(len(sorted_program_as_string)):
    sorted_program.append(sorted_program_as_string[i])

print(f"Day02_Part1: {total_distance(pattern, program)}")
print(f"Day02_Part2: {total_distance(pattern, sorted_program)}")
