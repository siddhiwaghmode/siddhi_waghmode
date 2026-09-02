# Write a Python program to find the two numbers whose product is
# maximum among all the pairs in a given list of numbers. Use the
# Python set.

li=[2,3,5,7,4]
s=set(li)
max_product=0
num1=0
num2=0
for i in s:
    for j in s:
        product=i * j
        if product > max_product:
            max_product=product
            num1=i
            num2=j
print("Number:",num1,num2)
print("Maximum product :",max_product)





