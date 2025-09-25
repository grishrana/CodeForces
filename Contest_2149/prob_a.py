no_test_case = int(input())

sol_arr = []

for _ in range(no_test_case):
    no_elements = int(input())
    arr = list(map(int, input().split()))
    negs = arr.count(-1)
    zero = arr.count(0)
    ops = zero
    if negs % 2 != 0:
        ops += 2

    sol_arr.append(ops)

for ops in sol_arr:
    print(ops)
