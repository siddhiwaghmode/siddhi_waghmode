# Create a class Shirt with members as sid,sname,type(formal etc), price and size(small,large etc) .
# Add following methods:
# g. Constructor (Support both parameterized and parameterless)
# h. Destructor
# i. ShowBook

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

# parameterized Constructor
s1=Shirt(1,"over size","baggy",1500,"large")


# parameterless Constructor
s2=Shirt()

print("----------shirt 1----------")
s1.ShowShirt()

print("-----------------Shirt 2----------------")
s2.ShowShirt()