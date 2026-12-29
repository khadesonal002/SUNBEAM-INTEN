class Author:
    def __init__(self,name):
        self.name = name

class Book:
    def __init__(self,title,author):
        self.title = title
        self.author = author

    def display(self):
                print("Book Title:",self.title)
                print("Author Name:",self.author.name)

#Creating Author object
a1 = Author("John")

#Creating Book object
b1 = Book("Python Programming",a1)

#Display details
b1.display()
