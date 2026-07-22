# Write a program to input angles of a triangle and check whether triangle is valid or not.
a=int(input("Enter first angle:"))
b=int(input("Enter Second angle:"))
c=int(input("Enter third angle:"))
if(a+b+c==180):
    print("valid Triangle")
else:
    print("Invalid Triangle")    