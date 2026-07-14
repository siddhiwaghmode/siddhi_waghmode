

# Write a program to calculate the percentage of a student based on marks of any 5 subjects.
# take input for user

Math=float(input('Enter marks of subject 1: '))
Science=float(input('Enter marks of subject 2: '))
Marathi=float(input('Enter marks of subject 3: '))
English=float(input('Enter marks of subject 4: '))
History=float(input('Enter marks of subject 5: '))

# perform operation

obtainmark=Math+Science+Marathi+English+History
total=500
percentage=(obtainmark/total)*100

# display result

print('obtainmark=',obtainmark)
print('percentage=',percentage,'%')