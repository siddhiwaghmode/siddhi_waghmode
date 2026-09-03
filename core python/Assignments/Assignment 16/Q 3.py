# Create a class Shirt with members as sid,sname,type(formal etc), price and
# size(small,large etc) .Add following methods:
# j. Constructor (Support both parameterized and parameterless)
# k. Destructor
# l. ShowBook
# m. For each size of shirt price should change by 10%.
# (eg. If 1000 is price then small price = 1000, medium = 1100,large=1200 and
# xlarge=1300) Use static concept.

class Shirt():
    def __init__(self,sid="unknown",sname="unknown",stype="unknown",price=2000,size="small"):
        self.sid=sid
        self.sname=sname
        self.stype=stype
        self.price=price
        self.size=size

    def __del__(self):
        print(f"shirt object {self.sid} is destroyed")

    def ShowShirt(self):
        print("Shirt ID:",self.sid)
        print("Shirt Name:",self.sname)
        print("Shirt stype:",self.stype)
        print("Shirt price:",self.price)
        print("Shirt size:",self.size)

    @staticmethod
    def get_price(price,size):
        if size=="small":
            return price
        elif size=="medium":
            return price+(price * 10 / 100)
        elif size=="large":
            return price+(price * 20 / 100)
        elif size=="xlarge":
            return price+(price * 30 / 100)
        else:
            return price
                    

# parameterized Constructor
s1=Shirt(1,"over size","sweatshirt",1500,"large")
s1.price=Shirt.get_price(1500,"large")
s1.ShowShirt()
print("------------------------")

s2=Shirt(2,"small size","T-shirt",1230,"small")
s2.price=Shirt.get_price(1230,"small")
s2.ShowShirt()
print("------------------------")

s3=Shirt(3,"medium size","Hoodie",1560,"medium")
s3.price=Shirt.get_price(1560,"medium")
s3.ShowShirt()
print("------------------------")

s4=Shirt(4,"xlarge size","formal-shirt",2000,"xlarge")
s4.price=Shirt.get_price(2000,"xlarge")
s4.ShowShirt()
print("------------------------")

# parameterless Constructor
s5=Shirt()