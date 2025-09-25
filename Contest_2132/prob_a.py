no_of_test_cases = int(input())
output = []
for _ in range(no_of_test_cases):
    len_a = int(input())
    a = input()
    len_b = int(input())
    b = input()
    seq = input()

    for i in range(len_b):
        if seq[i] == "V":
            a = b[i] + a
        else:
            a = a + b[i]

    output.append(a)

for o in output:
    print(o)
