class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
        self.available = True

    def borrow(self):
        if self.available:
            self.available = False
            print(self.title, "borrowed")
        else:
            print(self.title, "not available")

    def return_book(self):
        self.available = True
        print(self.title, "returned")

    def info(self):
        print("Title:", self.title)
        print("Author:", self.author)
        print("Pages:", self.pages)
        print("Available:", self.available)


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def show_books(self):
        for b in self.books:
            b.info()
            print("-------------")

    def find_book(self, title):
        for b in self.books:
            if b.title == title:
                return b
        return None

    def borrow_book(self, title):
        book = self.find_book(title)
        if book:
            book.borrow()

    def return_book(self, title):
        book = self.find_book(title)
        if book:
            book.return_book()


def create_library():
    lib = Library()

    b1 = Book("Python Basics", "John", 300)
    b2 = Book("OOP Guide", "Mike", 250)
    b3 = Book("Data Science", "Anna", 400)

    lib.add_book(b1)
    lib.add_book(b2)
    lib.add_book(b3)

    return lib


def run_library():
    library = create_library()

    library.show_books()

    library.borrow_book("Python Basics")
    library.return_book("Python Basics")

    library.show_books()


run_library()
