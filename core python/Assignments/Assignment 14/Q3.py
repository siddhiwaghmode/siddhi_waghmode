# Write a Python program to find all the unique words and count the frequency of occurrence from a given list of strings. Use Python set
# data type.

s=["apple","banana","apple","mango","apple"]
words=set(s)
for word in words:
    print(word,"=",s.count(word))

