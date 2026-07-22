# Write a program to input all sides of a triangle and check whether triangle is valid or not
a=int(input("Enter first angle:"))
b=int(input("Enter Second angle:"))
c=int(input("Enter third angle:"))
if(a+b>c) and(a+c>b) and (a+c>b):
    print("Valid triangle")
else:
    print("Invalid triangle")