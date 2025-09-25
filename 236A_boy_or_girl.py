name = input().strip()
unique_char = []
for i in name:
    if i in unique_char:
        continue
    else:
        unique_char.append(i)

if len(unique_char) % 2 != 0:
    print("IGNORE HIM!")
else:
    print("CHAT WITH HER!")
