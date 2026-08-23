# c. 1^1 + 2^2 + 3^3+ ...... n^n

def sum_power(n):
    return sum(i**i for i in range(1,n+1))
n=int(input("Enter value of n:"))
sum3=sum_power(n)
print(f'sum of series c is {sum3}.')