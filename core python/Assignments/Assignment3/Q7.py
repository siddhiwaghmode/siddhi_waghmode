# Write a program to check if user has entered correct userid and password.
userid=input("Enter user id:")
password=input("Enter password:")
if(userid=="admin" and password=="sid@25"):
    print(f'valid  userid and password.')
else:
    print(f'Invalid userid and password.')