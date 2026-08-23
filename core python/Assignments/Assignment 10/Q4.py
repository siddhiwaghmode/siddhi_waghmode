# Write a program to reverse the list.

list=[10,80,30,40,20,60]
reverse=[]
count=0
for i in list:
    count=count+1
    i=count - 1
while i>=0:
    reverse.append(list[i])
    i=i-1
print("Reverse list:",reverse)