data = open("day01_input_test.txt").read().strip().split("\n")
#data = open("day01_input.txt").read().strip().split("\n")

# dictionary, which counts each appearance of an id
count_each_id = {}
for id in data:
    if count_each_id.get(id):
        count_each_id[id] += 1
    else:
        count_each_id[id] = 1

# switches key and value per tuple
# (key, value) -> (value, key) so the sort()-function can sort by count per id
kvswapped = []
for key,value in count_each_id.items():
    kvswapped.append((value, key))
kvswapped.sort()

def prod(some_list: list):
    product = 1
    for i in range(len(some_list)):
        product = product * some_list[i]
    return product

most_common_ids = [int(kvswapped[-1][1]), int(kvswapped[-2][1]), int(kvswapped[-3][1])]
least_common_ids = [int(kvswapped[0][1]), int(kvswapped[1][1]), int(kvswapped[2][1])]

print(f"Day01_1: {prod(most_common_ids)}")
print(f"Day01_2: {prod(least_common_ids)}")
