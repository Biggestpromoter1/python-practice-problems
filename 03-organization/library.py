"""
Problem 2: Library System

Build a library management system using classes.
Think about what data and methods belong to each class.
"""

class Book:
    """Represents a single book in the library."""
    
    def __init__(self, title, author, isbn):
        """Initialize a book with its details."""
        # Your implementation
        pass
    
    def checkout(self):
        """Mark book as checked out."""
        # Your implementation
        pass
    
    def return_book(self):
        """Mark book as returned."""
        # Your implementation
        pass
    
    def is_available(self):
        """Check if book is available for checkout."""
        # Your implementation
        pass


class Member:
    """Represents a library member."""
    
    def __init__(self, name, member_id):
        """Initialize a member."""
        # Your implementation
        pass
    
    def borrow_book(self, book):
        """Add book to member's borrowed list."""
        # Your implementation
        pass
    
    def return_book(self, book):
        """Remove book from member's borrowed list."""
        # Your implementation
        pass


class Library:
    """Manages the entire library system."""
    
    def __init__(self, name):
        """Initialize the library."""
        # Your implementation
        pass
    
    def add_book(self, book):
        """Add a book to the library collection."""
        # Your implementation
        pass
    
    def add_member(self, member):
        """Register a new member."""
        # Your implementation
        pass
    
    def checkout_book(self, member_id, isbn):
        """Process a book checkout."""
        # Your implementation
        pass
    
    def return_book(self, member_id, isbn):
        """Process a book return."""
        # Your implementation
        pass
    
    def list_available_books(self):
        """Show all books that can be checked out."""
        # Your implementation
        pass
    
    def find_books_by_author(self, author):
        """Find all books by a specific author."""
        # Your implementation
        pass


# Test your library system here
if __name__ == "__main__":
    # Create library
    # library = Library("Lekki Community Library")
    
    # Add some books
    # book1 = Book("Django for Beginners", "William Vincent", "978-1735467221")
    # library.add_book(book1)
    
    # Add members
    # member1 = Member("David", "M001")
    # library.add_member(member1)
    
    # Test checkout/return
    
    pass