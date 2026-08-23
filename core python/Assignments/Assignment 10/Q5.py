# Accept a number from user and check if this element is present in the list or
# not. Also tell how many times it is present in the list.

lst=[10,20,50,40,50]
num=int(input("Enter number:"))
count=0
for i in lst:
    if i==num:
        count=count+1
if count>0:
    print("Element is present")
    print("number of occurrences:",count)
else:
    print("Element is not present")