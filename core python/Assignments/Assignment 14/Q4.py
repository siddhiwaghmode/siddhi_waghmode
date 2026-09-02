# Write a Python program that finds all pairs of elements in a list whose sum is equal to a given value.

# # Logic 
li=[2,4,3,5,7,8,1]
target=9
for i in range(len(li)):
    for j in range(i+1,len(li)):
        if li[i] + li[j] == target:
            print(li[i],li[j])

# # set method

li=[2,4,3,5,7,8,1]
target=0
s=set(li)
for i in s:
    x=target - i
    if x in s and i<x:
        print(i,x)