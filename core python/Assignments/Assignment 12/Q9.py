# Python Program to Calculate the Number of Words and the Number of
# Characters Present in a String

s="pyhon is a programming language"
words=1
character=0
for ch in s:
    if ch !=' ':
        character=character+1
    else:
        words=words + 1
print("character",character)
print("words",words)