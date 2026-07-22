# Write a program to check whether the triangle is equilateral, isosceles or scalene
a=int(input("Enter first side:"))
b=int(input("Enter second side:"))
c=int(input("Enter third side:"))
if(a==b==c):
    print("Equilateral Triangle")
elif(a==b or  b==c or a==c):
    print("isoscales Triangle")
else:
    print("Scalene Triangle")
