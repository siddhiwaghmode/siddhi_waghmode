# 13. Python Program to count number of digits and letters in a string.

s="siddhi2509"
letter=" "
digit=" "
for i in s:
    if i>='a' and i<='z':
      letter=letter+i
    if i>='A' and i<='Z':
       letter=letter+i
    if i>='0' and i<='9':
        digit=digit+i
print("digit:",digit)
print("Letter:",letter)
