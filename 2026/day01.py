#data = open("day01_input_test.txt").read().strip().split("\n")
data = open("day01_input.txt").read().strip().split("\n")

counting = {}

for id in data:
    if counting.get(id):
        counting[id] += 1
    else:
        counting[id] = 1

keys = []
for key in counting.items():
    keys.append(key)

keyswapped = []
for key, value in keys:
    keyswapped.append((value, key))

keyswapped.sort()

first = int(keyswapped[-1][1])
second = int(keyswapped[-2][1])
third = int(keyswapped[-3][1])

print(keyswapped)
print(f"{first} x {second} x {third} = {first * second * third}")

ffirst = int(keyswapped[0][1])
ssecond = int(keyswapped[1][1])
tthird = int(keyswapped[2][1])

print(f"{ffirst} x {ssecond} x {tthird} = {ffirst * ssecond * tthird}")