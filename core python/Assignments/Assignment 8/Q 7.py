# Write a program to find sum of digits of a number.

def sum_of_digit(num):
    sum=0
    while num > 0:
        digit=num % 10
        sum += digit
        num=num // 10
    return sum
num=int(input("enter number:"))
res=sum_of_digit(num)
print(f'sum of digit in {num} is  {res}')
