

start=int(input("Enter starting number:"))
end=int(input("Enter ending number:"))

print("Armstrong number is:")

for num in range(start,end+1):
    temp=num
    sum=0
    while temp>0:
        digit=temp%10
        sum=sum + digit**3
        temp=temp // 10
    if sum==num:
        print(num)