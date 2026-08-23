# Write a program to find factorial using recursion.

def factorial(num):
    if num==0 or num==1:
        return 1
    return num * factorial(num-1)
num=int(input("Enter value of num :"))
res=factorial(num)
print(f'factorial of {num} is {res}')