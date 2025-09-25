n = int(input())
colors = input()

counts = 0
for i in range(1, n):
    if colors[i - 1] == colors[i]:
        counts += 1

print(counts)
