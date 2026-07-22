# Write a program to calculate profit or loss.

cp=float(input("Enter cost price:"))
sp=float(input("Enter selling price:"))
if(sp>cp):
    print("profit:",sp-cp)
else:
    print("loss:",cp-sp)