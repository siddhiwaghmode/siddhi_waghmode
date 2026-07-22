# Input 5 subject marks from user and display grade(eg.First class,Second class ..)
m1=int(input("Enter first subject marks:"))
m2=int(input("Enter second subject marks:"))
m3=int(input("Enter Third subject marks:"))
m4=int(input("Enter Fourth subject marks:"))
m5=int(input("Enter fifth subject marks:"))
total=m1+m2+m3+m4+m5
per=total/5
print("total",total)
print("Percentage",per)
if(per>=60):
    print("First class")
elif(per>=50):
    print("Second Class")
elif(per>=35):
    print("Third Class")
else:
    print("Fail")