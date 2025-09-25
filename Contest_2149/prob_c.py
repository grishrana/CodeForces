no_test_cases = int(input())

sol_arr = []

for _ in range(no_test_cases):
    n, k = list(map(int, input().split()))
    arr = list(map(int, input().split()))

    no_k = 0
    present = set()
    for num in arr:
        if num == k:
            no_k += 1
        elif 0 <= num < k:
            present.add(num)

    missing_count = k - len(present)

    sol_arr.append(max(no_k, missing_count))

for sol in sol_arr:
    print(sol)
