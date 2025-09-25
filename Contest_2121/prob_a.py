no_of_cases = int(input())

total_distances = []

for _ in range(no_of_cases):
    n, s = list(map(int, list(input().split())))
    sequence = list(map(int, list(input().split())))
    total_distance = 0
    for i in range(n):
        if s >= sequence[-1]:
            total_distance = s - sequence[0]
        elif s <= sequence[0]:
            total_distance = sequence[-1] - s
        else:
            distance_back = s - sequence[0]
            distance_front = sequence[-1] - s

            if distance_back > distance_front:
                total_distance = distance_front + (sequence[-1] - sequence[0])
            else:
                total_distance = distance_back + (sequence[-1] - sequence[0])

    total_distances.append(total_distance)

for i in range(no_of_cases):
    print(total_distances[i])
