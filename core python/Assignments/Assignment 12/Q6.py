# Python Program to Take in a String and Replace Every Blank Space
# with Hyphen

str="I Love Python Programming"
new=" "
for i in str:
    if i==' ':
        new=new+'-'
    else:
        new=new+i
print(new)