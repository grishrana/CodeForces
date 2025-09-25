try:
    no_of_operations = int(input())
    initial_value = 0

    for i in range(no_of_operations):
        operation = list(input())
        if operation.count("+") == 2:
            initial_value += 1
        elif operation.count("-") == 2:
            initial_value -= 1
        else:
            continue

    print(initial_value)


except Exception as e:
    print(0)
