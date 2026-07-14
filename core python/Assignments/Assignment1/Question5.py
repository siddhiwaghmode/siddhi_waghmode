
# Write a program to enter P, T, R and calculate Compound Interest.

P=float(input('Enter Principal Amount:'))
R=float(input('Enter Rate of interest:'))
T=float(input('Enter Time of Years:'))

# Perform Operation

A=P*(1+R/100)**T
CI=A-P

# Display Result

print(f'compound interest is {CI} & Amount is {A}.')