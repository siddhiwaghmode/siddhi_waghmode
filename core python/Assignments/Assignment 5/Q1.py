# Write a program to prompt user to enter userid and password. If Id and
# password is incorrect give him chance to re-enter the credentials. Let him try 3
# times. After that program to terminate.


uid="admin"
pwd="1234"

count=1
while count<=3:
    user=input("Enter user id:")
    password=input("Enter Password:")

    if(user==uid and password==pwd):
        print("Login successful")
        break
    else:
        print("Invalid credentials")
if count>3:
    print("Account Terminated")