# WAP to calculate selling price of book based on cost price and discount.

cost=float(input("Enter cost price:"))
discount=float(input('Enter discount:'))
selling=cost-(cost*discount/100)
print("Selling price:",selling)