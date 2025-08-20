class Book:
    def __init__(self, title, author, available_copies):
        self.title = title
        self.author = author
        self.available_copies = available_copies

    def display_details(self):
        print(f"Title: {self.title}, Author: {self.author}, Available Copies: {self.available_copies}")


class Library:
    def __init__(self):
        self.list_of_books = []

    def add_book(self, book):
        self.list_of_books.append(book)
        print(f"Book '{book.title}' by {book.author} added to the library.")

    def remove_book(self, title):
        for book in self.list_of_books:
            if book.title == title:
                self.list_of_books.remove(book)
                print(f"Book '{title}' removed from the library.")
                return
            print(f"Book '{title}' not found in the library.")

    def lend_book(self, title):
        for book in self.list_of_books:
            if book.title == title:
                if book.available_copies > 0:
                    book.available_copies -= 1
                    print(f"One copy of '{title}' has been lent out.")
                else:
                    print(f"No copies of '{title}' are available to lend.")
                    return
                print(f"Book '{title}' not found in the library.")

    def return_book(self, title):
        for book in self.list_of_books:
            if book.title == title:
                book.available_copies += 1
                print(f"One copy of '{title}' has been returned.")
                return
            print(f"Book '{title}' not found in the library.")


book1 = Book("The Cousins", "Karen M McManus", 2)
book2 = Book("Twilight", "Stephenie Meyer", 0)

library = Library()

library.add_book(book1)
library.add_book(book2)

book1.display_details()

library.lend_book("The Cousins")
library.return_book("The Cousins")

library.remove_book("Twilight")