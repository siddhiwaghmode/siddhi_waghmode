# Write a program to find the second largest element in the list.

li=[10,60,50,120,90]
second=li[0]
largest=li[0]
for num in li:
    if(num > largest):
        second=largest
        largest=num
    elif(num > second and num!=largest):
        second=num
print("Second Largest",second)
        