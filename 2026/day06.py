data = open("day06_input.txt").read().strip().split("\n")

lights = {}
for row in data:
    light, rest = row.strip().split("-")
    for connected in rest.split(","):
        connected = connected.strip()
        lights.setdefault(light, set()).add(connected)
        lights.setdefault(connected, set()).add(light)
#print(f"Neighbours: {lights}")

neighbours_by_count = []
for light, nb in lights.items():
    neighbours_by_count.append((len(nb), light))
neighbours_by_count.sort()
#print(f"Neighbours_by_count: {neighbours_by_count}")

def build_grid(lights: dict[str, set[str]]) -> list[list[str]]:
    corner = None

    for light in lights:
        if len(lights[light]) == 2:
            corner = light
            break

    already_placed = {corner}
    first_row = [corner]

    current = corner

    for _ in range(len(lights)):
        candidates = []
        for light in lights[current]:
            if light not in already_placed and len(lights[light]) <= 3:
                candidates.append(light)
        next = candidates[0]
        for candidate in candidates:
            if len(lights[candidate]) < len(lights[next]):
                next = candidate

        first_row.append(next)
        already_placed.add(next)
        current = next

        if len(lights[current]) == 2:
            break

    width = len(first_row)
    height = len(lights) // width

    #print(f"-> center: {height // 2}")
    #print(width)
    #print(height)

    grid = [first_row]

    for i in range(1, height):
        new_row = []
        for upper_row in grid[i - 1]:
            lower_row = lights[upper_row] - already_placed
            light = lower_row.pop()
            new_row.append(light)
            already_placed.add(light)
        grid.append(new_row)
    return grid

def find_center(grid: list[list[str]]):
    center = len(grid) // 2
    return grid[center][center]

def get_id_by_pos(grid: list[list[str]], x: int, y: int):
    return grid[x][y]

def get_pos_by_id(grid: list[list[str]], id: str):
    for x in range(len(grid)):
        for y in range(len(grid)):
            if id == grid[x][y]:
                return (x,y)
    return None

print(find_center(build_grid(lights)))
#print(get_id_by_pos(build_grid(lights), 11, 20))
#print(get_pos_by_id(build_grid( lights), "2026"))
