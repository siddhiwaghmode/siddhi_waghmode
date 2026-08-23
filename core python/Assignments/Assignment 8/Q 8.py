# Write a program find reverse of a number

def rev_no(num):
    rev=0
    while num > 0:
        d=num % 10
        rev=rev * 10 + d
        num//=10
    return rev
num=int(input("Enter number:"))
res=rev_no(num)
print(f'rev number of {num} is {res}.')