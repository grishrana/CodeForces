try:
    m, n = map(int, list(input().split()))
    total_dominos = int((m * n) / 2)
    print(total_dominos)

except Exception as e:
    print(0)
