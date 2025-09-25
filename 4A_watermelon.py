w = int(input())
try:
    if (w % 2 == 0) and (w != 2):
        print("YES")
    else:
        print("NO")
except Exception as e:
    print("NO")
