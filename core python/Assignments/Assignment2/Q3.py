# Convert distant given in feet and inches into meter and centimeter.

feet=float(input("Enter feet:"))
inch=float(input("Enter inches:"))
total_inches=feet*12+inch
cm=total_inches*2.54
meter=cm/100
print("meter",meter)
print("centimeter",cm)