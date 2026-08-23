# b. 1!+ 2! + 3! + 4!+..... + n!

import math 
def sum_Factorial(n):
    return sum(math.factorial(i) for i in range (1,n+1))
n=int(input("Enter value of n:"))
sum2=sum_Factorial(n)
print(f'sum of series B :{sum2}.')