no_words = int(input())
words = []
for i in range(no_words):
    string = input()
    words.append(string)
    if len(words[i]) > 10:
        words[i] = f"{words[i][0]}{len(words[i]) - 2}{words[i][-1]}"

for i in range(no_words):
    print(words[i])
