data = open("day03_input.txt").read().strip().split("\n")

print(data)


def check_square(i: int, j: int) -> int:
    count = 0
    for k in range(len(data[0])- i):
        if j + k < len(data) and data[i+k][j] == "#" and data[i+k][j+k] == "#" and data[i][j+k] == "#" and i + k != i:
            #print(f"found square at: {data[i][j]}, {data[i+k][j]}, {data[i][j+k]}, {data[i+k][j+k]}")
            print(f"found square at: ({i}, {j}), ({i+k}, {j}), ({i}, {j+k}), ({i+k}, {j + k})")
            count += 1

    return count


counter = 0
for i in range(len(data[0])):
    for j in range(len(data)):
        if data[i][j] == "#":
            print(f"found tree at: {i}, {j}")
            counter += check_square(i, j)
                
print(counter)