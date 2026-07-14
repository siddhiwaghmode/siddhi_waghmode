# WAP to calculate total salary of employee based on basic, da=10% of basic,ta=12% of basic, hra=15% of basic.

basic=float(input("Enter basic salary:"))
da=basic*0.10
ta=basic*0.12
hr=basic*0.15
total=basic+da+ta+hr
print("Total salary:",total)