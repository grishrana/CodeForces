coordinate = int(input())
steps = 0

while coordinate > 0:
    if coordinate % 5 >= 0 and coordinate >= 5:
        steps = steps + coordinate // 5
        coordinate %= 5

    elif coordinate % 4 >= 0 and coordinate >= 4:
        steps = steps + coordinate // 4
        coordinate %= 4

    elif coordinate % 3 >= 0 and coordinate >= 3:
        steps = steps + coordinate // 3
        coordinate %= 3

    elif coordinate % 2 >= 0 and coordinate >= 2:
        steps = steps + coordinate // 2
        coordinate %= 2

    else:
        steps += 1
        coordinate -= 1

print(steps)
