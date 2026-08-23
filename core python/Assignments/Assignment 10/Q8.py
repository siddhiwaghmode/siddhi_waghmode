# Write a program to create a duplicate of an existing list. It should not point to
# same list.

li=[10,20,30,40,50,60]
li1=[]
for i in li:
    li1.append(i)
print("Before Duplicate of exiting list",li1)
li1[0]=500
print("After Duplication of exiting list",li1)