# # WAP to check if given number Strong Number.

num=int(input("Enter number:"))
sum=0
temp=num
while(num>0):
     d=num%10
     fact=1
     for i in range(1,d+1):
         fact*=i
     sum+=fact
     num=num//10
if(sum==temp):
     print("strong number")
else:
     print("not strong number")
    

