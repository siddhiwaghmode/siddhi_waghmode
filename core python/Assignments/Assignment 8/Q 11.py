# WAP to check if a given number is Armstrong number or not. For
# each task create separate functions.


def count_digit(num):
    count=0
    temp=num
    while temp>0:
        count +=1
        temp//= 10
    return count
def is_armstrong(num):
    digit_count=count_digit(num)
    temp=num
    total=0
    while temp > 0:
        digit=temp %10
        total += digit ** digit_count
        temp //= 10
    return total==num
num=int(input("Enter number"))
if is_armstrong(num):
    print(f'{num} number is armstrong')
else:
    print(f'{num} number is not armstrong')

