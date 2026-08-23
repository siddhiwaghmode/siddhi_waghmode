# Python Program to count number of lowercase characters in a string.

s="python programming"
count=0
for i in s:
    if i>='a'and i<='z':
        count=count+1
print(count)