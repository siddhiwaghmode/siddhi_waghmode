# Python Program to Count the Number of Vowels in a String

str="python programming"
count=0
for ch in str:
    if(ch=='a' or ch=='e' or ch=='i' or ch=='o' or ch=='u'):
        count+=1
    elif(ch=='A' or ch=='E' or ch=='I' or ch=='O' or ch=='U'):
        count+=1
print("Number of vowel in string:",count)


