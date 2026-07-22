# Write a program to prompt user to enter userid and password. After verifying
# userid and password display a 4 digit random number and ask user to enter the
# same. If user enters the same number then show him success message otherwise
# failed. (Something like captcha)

import random
userId=input("Enetr the userid:")
password=input('Enetr password:')
if(userId=="admin" and password=="siddhi#09"):
    captch=random.randint(1000,9999)
    print("captch:",captch)
    user=int(input("enter user:"))
    if(user==captch):
        print("Login Successful")
    else:
        print("captch Failed")
else:
    print("Invalid userId and Password")