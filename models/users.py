from abc import ABC, abstractmethod
from models.book import Book

class User(ABC):
    # The reason we don't add a constructor is because its an abstract class
    # It's just creating an interface
    name: str
    borrowed_books: list[Book]

    @abstractmethod
    def get_user_info(self) -> str:
        pass

    @abstractmethod
    def borrow_book(self, book: Book) -> None:
        pass
    
    @abstractmethod
    def return_book(self, book:Book) -> None:
        pass

class Member(User):
    def __init__(self, name):
        self.name = name
        self.borrowed_books = []
    
    def borrow_book(self, book):
        self.borrowed_books.append(book)

    def return_book(self, book):
        self.borrowed_books.remove(book)
    
    def get_user_info(self):
        return f"Member: {self.name}"

class Librarian(User):
    def __init__(self, name):
        self.name = name
        self.borrowed_books = []
    
    def get_user_info(self):
        return f"Librarian {self.name}"
    