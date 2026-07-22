# WAP to check if given number is Perfect Number.
num=int(input("enter number:"))
sum=0
for i in range(1,num):
    if(num % i==0):
        sum=sum+i
if(sum==num):
    print("Perfect number")
else:
    print("not perfect number")
