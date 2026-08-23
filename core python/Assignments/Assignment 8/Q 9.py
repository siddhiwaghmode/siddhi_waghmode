# Write a program to check if entered number is a palindrome or not.

def palindrome_no(num):
    temp=num
    rev=0
    while(temp > 0):
        d=temp % 10
        rev=rev * 10 + d
        temp //= 10
    if(num == rev):
        print(f'Number is palindrome:')
    else:
        print(f'Number is not palindrome.')
num=int(input("Enter number:"))
palindrome_no(num)

