matrix = []
pos = []
for i in range(5):
    row = list(map(int, list(input().split())))

    if 1 in row:
        j = row.index(1)
        pos.append(i + 1)
        pos.append(j + 1)

    matrix.append(row)

steps = abs(3 - pos[0]) + abs(3 - pos[1])  # Using Manhattan Distance

print(steps)
