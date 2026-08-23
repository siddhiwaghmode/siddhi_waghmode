# 15. Python Program to find larger string without using built-in functions.

s1='python'
s2='programming'
count1=0
count2=0
for ch in s1:
    count1=count1+1
for ch in s2:
    count2=count2+1
if count1 > count2:
    print(s1)
elif count2 > count1:
    print(s2)
else:
    print("Both are Equal")