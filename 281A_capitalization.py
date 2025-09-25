words = list(input().split())
capitalized = []
for word in words:
    word = word.replace(word[0], word[0].upper(), 1)
    capitalized.append(word)
print(" ".join(capitalized))
