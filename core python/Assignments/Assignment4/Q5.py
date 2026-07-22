# WAP to print Fibonacci series upto n.
n=int(input("Enter fibonacci series:"))
a=-1
b=1
for i in range(5):
    c=a+b
    print(c)
    a=b
    b=c