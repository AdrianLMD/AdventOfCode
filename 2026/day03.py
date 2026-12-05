#data = open("day03_input.txt").read().strip().split("\n")
data = open("day03_input_test.txt").read().strip().split("\n")

print(data[0][2])

def check_tilted_square(i: int, j: int) -> int:
    count = 0
    for k in range(len(data[0])):
        if j + int(k/2) <= len(data) and j - int(k/2) >= 0 and k!=0 and data[i+k][j]:
            break

    return count

def check_diamond(i: int, j: int) -> int:
    count = 0
    for k in range(len(data[0]) - i ):
        #print(f"k: {k}, {len(data)}, j+k: {j+k}, k/2 = {int(k/2)}")
        if j + int(k/2) <= len(data) and j - int(k/2) >= 0 and k != 0 and k%2 == 0 and data[i+k][j] == "#" and data[i + int(k/2)][j+ int(k/2)] and data[i + int(k/2)][j - int(k/2)]:
            print(f"found diamond at: ({i}, {j}), ({i + int(k/2)}, {j+ int(k/2)}), ({i}, {j + int(k/2)}), ({i - (int(k/2))}, {j - int(k/2)})")
            count += 1

    return count

def check_square(i: int, j: int) -> int:
    count = 0
    for k in range(len(data[0]) - i):
        if j + k < len(data) and data[i+k][j] == "#" and data[i+k][j+k] == "#" and data[i][j+k] == "#" and i + k != i:
            print(f"found square at: ({i}, {j}), ({i+k}, {j}), ({i}, {j+k}), ({i+k}, {j + k})")
            count += 1

    return count


counter = 0
for i in range(len(data[0])):
    for j in range(len(data)):
        if data[i][j] == "#":
            print(f"found tree at: {i}, {j}")
            counter += check_square(i, j) + check_diamond(i, j)
                
print(counter)