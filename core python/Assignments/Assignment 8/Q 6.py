# Write a program to find print the following Fibonacci series using functions:
# 1 1 2 3 5 8 n terms

def fibonocci(n):
    a=1
    b=1
    if n==1:
        print(a)
    elif n==2:
        print(a,b)
    else:
        print(a,b,end=" ")
        for i in range(3,n+1):
            c=a+b
            print(c,end=" ")
            a=b
            b=c
n=int(input("Enter the number of terms:"))
fibonocci(n)
