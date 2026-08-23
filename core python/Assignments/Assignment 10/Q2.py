# Write a program to find maximum and minimum element in a list.


li=[10,50,90,60,80]
max=li[0]
min=li[0]
for num in li:
    if(num > max):
        max=num
    if(num < min):
        min=num
print(max)
print(min)
