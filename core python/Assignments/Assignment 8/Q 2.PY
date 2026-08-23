# Write a program to calculate area of circle

def area(r):
    radius=3.14*r*r
    return radius
radius=float(input("Enter radius:"))
print("Area of circle:",area(radius))