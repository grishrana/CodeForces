str1, str2 = list(input().lower().split())
print(str1)
print(str2)
if str1 == str2:
    print(0)
elif str1 > str2:
    print(1)
elif str1 < str2:
    print(-1)
