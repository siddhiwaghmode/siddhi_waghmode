# Write a program to check if given number is Armstrong or not using recursive function.

def armstrong(num,power):
    if num==0:
        return 0
    return(num % 10)**power + armstrong(num // 10,power)
num=int(input("Enter number :"))
digit=len(str(num))
if armstrong(num,digit)==num:
    print("Armstrong number")
else:
    print("Not Armstrong number")