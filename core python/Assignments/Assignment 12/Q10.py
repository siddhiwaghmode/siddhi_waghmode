# 10.Python Program to Take in Two Strings and Display the Larger String
# without Using Built-in Functions


s1='python program'
s2='java'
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