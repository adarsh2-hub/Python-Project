class Book:
    def __init__(self,title,author="unknow"):
        self.title=title
        self.author=author
    def show_book(self):
        print(f"Title is:{self.title} and Author is:{self.author}")
book3=Book("Bayasade Banda Bhagya..")
book1=Book("Appana Pritiyalli..","Adarsh")
book2=Book("Ammana Pritiyalli..","Abhishek")
book1.show_book()
book2.show_book()
book3.show_book()