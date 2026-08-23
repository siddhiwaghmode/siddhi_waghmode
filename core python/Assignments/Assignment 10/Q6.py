# Write a program to remove duplicates from the list.

li=[10,20,10,30,40,10,20]
li1=[]
for i in li:
    count=0
    for j in li1:
      if i==j:
       count=1
       break
    if count==0:
       li1.append(i)
print(li)
print(li1)