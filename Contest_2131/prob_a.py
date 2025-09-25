no_of_cases = int(input())
counts = []
for _ in range(no_of_cases):
    n = int(input())
    a = list(map(int, list(input().split())))
    b = list(map(int, list(input().split())))
    counter = 0

    s1_idx = [i for i in range(n) if a[i] > b[i]]
    s2_idx = [i for i in range(n) if a[i] < b[i]]
    if s1_idx != []:
        while True:
            for i in s1_idx:
                if a[i] > b[i]:
                    if i in s2_idx:
                        s2_idx.remove(i)
                    a[i] -= 1
                    if a[i] <= b[i]:
                        s1_idx.remove(i)
                    break

            for i in s2_idx:
                if a[i] < b[i]:
                    if i in s1_idx:
                        s1_idx.remove(i)
                    a[i] += 1
                    if a[i] >= b[i]:
                        s2_idx.remove(i)
                    break

            counter += 1
            if s1_idx == []:
                break

    counts.append(counter + 1)

for i in counts:
    print(i)
