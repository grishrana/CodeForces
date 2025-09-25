n = int(input())
ans = []
for i in range(n):
    a, x, y = list(map(int, input().split()))
    x_y_diff = abs(x - y)
    a_x_diff = abs(a - x)
    a_y_diff = abs(a - y)

    if x_y_diff < a_x_diff and x_y_diff < a_y_diff:
        ans.append("YES")
        continue
    elif a == int((x + y) / 2):
        ans.append("NO")
        continue
    else:
        start_x = x - a_x_diff - 1 if x - a_x_diff - 1 >= 0 else 0
        start_y = y - a_y_diff - 1 if y - a_y_diff - 1 >= 0 else 0
        end_x = x + a_x_diff
        end_y = y + a_y_diff

        for j in range(start_x, end_x):
            if j != a:
                if x - j < a_x_diff and y - j < a_y_diff:
                    ans.append("YES")
                    break
                else:
                    continue
            else:
                continue

        if ans[i] != "YES":
            ans.append("NO")

for i in ans:
    print(i)
