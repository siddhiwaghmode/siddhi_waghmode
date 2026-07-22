# WAP to check if a given number is prime number or not.
num=int(input("Enter number:"))
for i in range(2,num):
    print(i)
    if(num%i==0):
        print(f"{num} is not Prime number")
        break
else:
    print(f"{num} is prime number")