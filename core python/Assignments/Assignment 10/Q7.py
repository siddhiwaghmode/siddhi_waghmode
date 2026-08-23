# Write a program to create a new list from existing list which contains cube of
# each number of list.

li=[2,3,4,5,6,7,8,9]
cube=[]
for i in li:
    cube.append(i**3)
print("original list",li)
print("Cube",cube)