# Write a Python program to find the longest common prefix of all strings. Use the Python set.

strings=["flower","flow","flight"]
prefix=" "
for i in range(len(strings[0])):
    s=set()
    for word in strings:
        s.add(word[i])
    if len(s)==1:
        prefix=prefix + strings[0][i]
    else:
        break
print("Longest common prefix :",prefix)