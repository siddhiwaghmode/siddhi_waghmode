# Create a class Book with members as bid,bname,price and author.Add following
# methods:
# a. Constructor (Support both parameterized and parameterless)
# b. Destructor
# c. ShowBook
# d. Add static variable count and also maintain count of objects created.

class Book:
    count=0
    def __init__(self,bid="unknown",bname="unknown",price=150,author="unknown"):
        self.bid=bid
        self.bname=bname
        self.price=price
        self.author=author
        Book.count+=1
    def __del__(self):
        print(f"\n book object {self.bid} is destroyed ")

    def ShowBook(self):
        print("Book ID:",self.bid)
        print("Book Name:",self.bname)
        print("Book Price:",self.price)
        print("Book Author:",self.author)

# parameterized Constructor
b1=Book(101,"Wings of fire",300,"A.P.J.Abdul kalam")
b1.ShowBook()
print("--------------------------------")

b2=Book(123,"python programming",500,"john")
b2.ShowBook()
print("-----------------------------------")

b3=Book(103,"Data Science",600,"smith")
b3.ShowBook()
print("--------------------------------")

#parameterless Constructor
b4=Book()
b4.ShowBook()
print("-------------------------------")

print("Total object created:",Book.count)