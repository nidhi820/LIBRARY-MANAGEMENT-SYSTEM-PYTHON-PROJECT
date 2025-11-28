# book.py
class Book:
    def __init__(self, title, author, isbn, status="available"):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.status = status
 
    def __str__(self):
        return f"{self.title} by {self.author} | ISBN: {self.isbn} | Status: {self.status}"
 
    def to_dict(self):
        return {
            "title": self.title,
            "author": self.author,
            "isbn": self.isbn,
            "status": self.status
        }
 
    def issue(self):
        if self.status == "available":
            self.status = "issued"
            return True
        return False
 
    def return_book(self):
        if self.status == "issued":
            self.status = "available"
            return True
        return False
 
    def is_available(self):
        return self.status == "available"
 
# | Method | Purpose |
 
 
# | `__init__` | Creates a new Book object |
 
# | `__str__` | Pretty print of the object |
 
# | `to_dict` | Convert to dictionary for JSON |
 
# | `issue` | Issue the book if available |
 
# | `return_book` | Return the book if issued |
 
# | `is_available` | Check if book is available |