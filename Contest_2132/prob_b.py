no_of_test_cases = int(input())
output = []
for _ in range(no_of_test_cases):
    n = int(input())
    k = 1
    x_list = []
    while (1 + 10**k) <= n:
        y = 1 + 10**k
        if n % y != 0:
            k += 1
            continue
        x = n // y
        x_list.append(x)
        k += 1

    if len(x_list) == 0:
        output.append(0)
    else:
        output.append(x_list)

for o in output:
    if isinstance(o, int):
        print(o)
    else:
        print(len(o))
        o = list(map(str, sorted(o)))
        o = " ".join(o)
        print(o)
