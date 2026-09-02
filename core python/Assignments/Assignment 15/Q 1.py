# Create a class Book with members as bid,bname,price and author.Add following
# methods:
# a. Constructor (Support both parameterized and parameterless)
# b. Destructor
# c. ShowBook

class Book:
    def __init__(self,bid="unknown",bname="unknown",price=150,author="unknown"):
        self.bid=bid
        self.bname=bname
        self.price=price
        self.author=author
    
    def __del__(self):
        print(f"book object {self.bid} is destroyed ")

    def ShowBook(self):
        print("Book ID:",self.bid)
        print("Book Name:",self.bname)
        print("Book Price:",self.price)
        print("Book Author:",self.author)

# parameterized Constructor
b1=Book(101,"Wings of fire",300,"A.P.J.Abdul kalam")

#parameterless Constructor
b2=Book()

print("------ Book 1----------")
b1.ShowBook()

print("\n------------Book 2------------------")
b2.ShowBook()