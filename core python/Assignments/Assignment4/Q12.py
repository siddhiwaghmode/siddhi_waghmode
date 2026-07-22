# Write a program to check if given number is Armstrong number or not.
num=int(input("Enter number:"))
count=len(str(num))
temp=num
rev=0
while(num>0):
    d=num%10
    num=num//10
    rev=rev+(d**count)
if(rev==temp):
    print("Armstrong number")
else:
    print("Not Armstrong number")
