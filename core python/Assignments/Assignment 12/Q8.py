# Python Program to Remove the Characters of Odd Index Values in a String

str="python programming"
count=0
for i in str:
    count=count+1
new=" "
for i in range(count):
    if i % 2 ==0:
        new=new+str[i] 
print(new) 