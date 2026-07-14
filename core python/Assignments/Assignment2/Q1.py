# Convert the time entered in hh,min and sec into seconds.

h=int(input('Enter Hours:'))
min=int(input("Enter minutes:"))
sec=int(input('Enter second:'))
Total=h*3600+min*60+sec
print("Total second:",Total)