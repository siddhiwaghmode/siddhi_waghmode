# Python Program to Count the Frequency of Words Appearing in a String Usinga Dictionary

a="apple banana apple mango apple"
words=a.split()
d={}
for word in words:
    if word in d:
        d[word]=d[word]+1
    else:
        d[word]=1
print(d)