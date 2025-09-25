no_test_cases = int(input())
series_list = []
for _ in range(no_test_cases):
    n = int(input())
    series = []
    cond_1 = True
    cond_2 = True
    i = 0
    # for i in range(n):
    #     if i == 0:
    #         series.append(-1)
    #     else:
    #         if (i + 1) % 2 != 0:
    #             series.append(-(i + 1))
    #         else:
    #             series.append(i + 1)

    while (cond_1 & cond_2) and (i < n):
        if i == 0:
            series.append(-1)
            i += 1
            continue

        else:
            if (i + 1) % 2 != 0:
                series.append(-(i + 1))

                for j in range(i):
                    if series[j] * series[j + 1] >= 0:
                        cond_1 = False

                j = i
                while j >= 2:
                    s = sum(series[:j])
                    if s < 0:
                        cond_2 = False
                        j -= 1

                i += 1
            else:
                series.append(i + 1)
                i += 1

    series_list.append(series)

for i in series_list:
    print(i)
