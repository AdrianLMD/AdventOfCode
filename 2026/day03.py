#data = open("day03_input.txt").read().strip().split("\n")
data = open("day03_input_test.txt").read().strip().split("\n")

print(data[0][2])
"""
def check_tilted_square(i: int, j: int) -> int:
    count = 0
    for k in range(len(data)):
        if j + int(k/2) <= len(data) and j - int(k/2) >= 0 and k!=0 and data[i+k][j]:
            break

    return count
"""
"""
def check_diamond(i: int, j: int) -> int:
    count = 0
    for k in range(len(data[0]) - i ):
        #print(f"k: {k}, {len(data)}, j+k: {j+k}, k/2 = {int(k/2)}")
        if j + int(k/2) <= len(data) and j - int(k/2) >= 0 and k != 0 and k%2 == 0 and data[i+k][j] == "#" and data[i + int(k/2)][j+ int(k/2)] and data[i + int(k/2)][j - int(k/2)]:
            print(f"found diamond at: ({i}, {j}), ({i + int(k/2)}, {j+ int(k/2)}), ({i}, {j + int(k/2)}), ({i - (int(k/2))}, {j - int(k/2)})")
            count += 1

    return count
"""

def check_square(i: int, j: int) -> int:
    count = 0
    for k in range(len(data) - i):
        if j + k < len(data[0]) and data[i+k][j] == "#" and data[i+k][j+k] == "#" and data[i][j+k] == "#" and i + k != i:
            print(f"found square at: ({i}, {j}), ({i+k}, {j}), ({i}, {j+k}), ({i+k}, {j + k})")
            count += 1

    return count

def check_square(i: int, j: int, vec: tuple[int, int], forest: list[str]) -> int:
    valid = []
    if vec[0] > i:
        inverse_vec = (abs(vec[1]), vec[0] * -1)
    else:
        inverse_vec = (abs(vec[1]), vec[0])
    if (i + vec[0] + inverse_vec[0] <= len(forest) and
        j + vec[1] + inverse_vec[1] <= len(forest[1]) and
        forest[i + vec[0]][j + vec[1]] == "#" and 
        forest[i + inverse_vec[0]][j + inverse_vec[1]] == "#" and 
        forest[i + vec[0] + inverse_vec[0]][j + vec[1] + inverse_vec[1]] == "#" and
        forest[i][j] == "#"
        ):
        print(f"i: {i}, j: {j}, vec:{vec}, invec: {inverse_vec}")
        valid.append(forest[i][j])
        valid.append(forest[i + vec[0]][j + vec[1]])
        valid.append(forest[i + inverse_vec[0]][j + inverse_vec[1]])
        valid.append(forest[i + vec[0] + inverse_vec[0]][j + vec[1] + inverse_vec[1]])
        return 1
    else:
        return 0



def find_neighbour(i: int, j: int, forest: list[str]) -> list[tuple]:
    vectors = []
    for x in range(i, len(forest)):
        for y in range(len(forest[i])):
            #print(f"{x} and {y}")
            if forest[x][y] == "#" and (x != i or y != j):
                #print(f"{x-i}, {y-j}")
                vectors.append((x - i, y -  j))
    return vectors


counter = 0

for i in range(len(data)):
    for j in range(len(data[i])):
        if data[i][j] == "#":
            print(f"found tree at: {i}, {j}")
            
            for vec in find_neighbour(i, j, data):
                print(f"{vec} and {i} and {j}")
                counter += check_square(i, j, vec, data)
            #counter += check_square(i, j) + check_diamond(i, j)

print(f"Final count: {counter/2}")
                
