# Create a class Product with members as pid,pname,price and quantity .Add
# following methods:
# e. Constructor (Support both parameterized and parameterless)
# f. Destructor
# g. ShowBook
# h. Add static member discount.
# i. Provide methods for applying discount on price of product.

class Product():
    discount=10
    def __init__(self,pid="unknown",pname="unknown",price=500,quantity="unknown"):
        self.pid=pid
        self.pname=pname
        self.price=price
        self.quantity=quantity

    def __del__(self):
        print(f"\n product object {self.pid} is distroyed")

    def ShowProduct(self):
        print("product ID:",self.pid)
        print("product Name:",self.pname)
        print("product Price:",self.price)
        print("product quantity:",self.quantity)

    def apply_discount(self):
        dis_amt=self.price*Product.discount / 100
        final_price=self.price-dis_amt
        return final_price

# parameterized Constructor
print("------ Product 1----------")
p1=Product(101,"laptop",570000,10)
p1.ShowProduct()
print("Price after Discount:",p1.apply_discount())


#parameterless Constructor
print("\n------------Product 2------------------")
p2=Product()
p2.ShowProduct()
print("Price after Discount:",p2.apply_discount())
