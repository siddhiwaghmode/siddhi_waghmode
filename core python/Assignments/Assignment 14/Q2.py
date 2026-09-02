#Write a Python program to remove the intersection of a second set
# with a first set

s1={10,20,30,40,50}
s2={40,50,60,70,80}
s2.difference_update(s1)
print(s2)