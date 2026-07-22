# Write a program to check if given 3 digit number is a palindrome or not.
num=int(input("enter number:"))
temp=num

d1=num%10
num=num//10

d2=num%10
num=num//10

d3=num%10

rev=d1*100+d2*10+d3
if(temp==rev):
    print("palindrome")
else:
    print("Not palindrome")