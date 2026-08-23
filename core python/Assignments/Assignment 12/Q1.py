# Python Program to Replace all Occurrences of ‘a’ with $ in a String


s="banana"
new=" "
for i in s:
    if i=='a':
       new= new + '$'
    else:
        new= new + i
print(new)
