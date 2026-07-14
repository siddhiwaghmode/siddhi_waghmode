
# Write a program to enter P, T, R and calculate Simple Interest.

P=float(input('Enter Principal Amount:'))
R=float(input('Enter Rate of interest:'))
T=float(input('Enter Time of Years:'))

# Perform Operation

SI=(P*R*T)/100

# Display Result

print(f'Simple interest is {SI}.')