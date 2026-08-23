# 11. Python Program to replace every blank space with hyphen in a string.

s="python program"
new=""
for i in s:
    if i==' ':
        new=new + '-'
    else:
        new=new + i
print(new)
    