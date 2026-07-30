# Enter number of students from user. For those many students accept marks of 5
# subject marks from user and calculate percentage. Display all percentage and
# average percentage of students.

n=int(input("Enter number of student:"))
total_per=0
for i in range(1,n+1):
    print()
    print("student",i)

    m1=int(input("Enter marks of subject 1:"))
    m2=int(input("Enter marks of subject 2:"))
    m3=int(input("Enter marks of subject 3:"))
    m4=int(input("Enter marks of subject 4:"))
    m5=int(input("Enter marks of subject 5:"))

    total=m1+m2+m3+m4+m5
    per=total/5

    print("Percentage",per)
    total_per=total_per + per
average=total_per / n
print()
print("Average Percentage=",average)