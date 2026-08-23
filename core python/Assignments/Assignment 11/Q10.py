# 10. Write a program to print list after removing even numbers.

li=[10,15,20,25,30]
for i in li:
    if i%2==0:
        li.remove(i)
print("List after removing even number:",li)