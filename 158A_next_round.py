try:
    no_items, k = map(int, list(input().split()))
    scores = list(map(int, list(input().split())))

    qualified_count = 0
    for i in range(no_items):
        if (scores[i] >= scores[k - 1]) and (scores[i] != 0):
            qualified_count += 1

    print(qualified_count)

except Exception as e:
    print(0)
