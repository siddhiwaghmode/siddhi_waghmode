# Create a class Product with members as pid,pname,price and quantity .
# Add following methods:
# d. Constructor (Support both parameterized and parameterless)
# e. Destructor
# f. ShowBook

class Product():
    def __init__(self,pid="unknown",pname="unknown",price=500,quantity="unknown"):
        self.pid=pid
        self.pname=pname
        self.price=price
        self.quantity=quantity

    def __del__(self):
        print(f"product object {self.pid} is distroyed")

    def ShowProduct(self):
        print("product ID:",self.pid)
        print("product Name:",self.pname)
        print("product Price:",self.price)
        print("product quantity:",self.quantity)

# parameterized Constructor
p1=Product(101,"laptop",570000,10)

#parameterless Constructor
p2=Product()
print("------ Product 1----------")
p1.ShowProduct()

print("\n------------Product 2------------------")
p2.ShowProduct()