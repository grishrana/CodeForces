no_test_cases = int(input())

sol_arr = []

for _ in range(no_test_cases):
    n = int(input())
    arr = list(map(int, input().split()))

    arr.sort(reverse=True)

    if n == 2:
        sol_arr.append(arr[0] - arr[1])
        continue

    diff_arr = [arr[x] - arr[x + 1] for x in range(0, n, 2)]

    sol_arr.append(max(diff_arr))

for sol in sol_arr:
    print(sol)
