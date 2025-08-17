from models.book import Book
from models.users import User, Member

class Library:
    def __init__(self, name):
        self.name = name
        self.books: list[Book] = []
        self.users: list[User] = []
    
    def add_book(self, book: Book) -> None:
        self.books.append(book)
    
    def register_user(self, user:User) -> None:
        self.users.append(user)
    
    def find_book(self, title: str) -> Book | None:
        for book in self.books:
            if title == book.title:
                return book
        return None

new_book = Book("Deep Dive into Design Patterns", "Alexander Shvet", "00293203920")
new_user = Member("Larry")

new_library = Library("Akamba House")
new_library.add_book(new_book)
