# Write a program to find sum of following series using functions :
# a. 1+ 2 + 3 + 4+..... + n

def sum_Series1(n):
    return sum(range(1,n+1))
n=int(input("Enter the number:"))
sum1=sum_Series1(n)
print(f'sum of series 0 is {sum1}')
   