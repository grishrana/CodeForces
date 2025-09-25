limak, bob = list(map(int, input().split()))
years = 0
if limak == bob:
    print(1)
else:
    while limak <= bob:
        limak *= 3
        bob *= 2
        years += 1

    print(years)
