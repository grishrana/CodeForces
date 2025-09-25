no_problems = int(input())
problems_solved_count = 0
for i in range(no_problems):
    sol_known_list = list(map(int, list(input().split())))
    if sol_known_list.count(1) > 1:
        problems_solved_count += 1
    else:
        continue

print(problems_solved_count)
