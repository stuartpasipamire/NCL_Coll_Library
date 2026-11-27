
from collections import deque


class Book:
    """
    Represents a book in the NCL-Coll Library.
    Stores book information, availability, borrowing
    statistics and a queue of members waiting for the book.
    """

    def __init__(self, title, author, isbn, genre):
        """Initialises a book with its details and default status."""
        self.title = title
        self.author = author
        self.isbn = isbn
        self.genre = genre
        self.available = True
        self.borrow_count = 0

        # Queue for members waiting for this book (FIFO)
        self.waiting_list = deque()

    def display_details(self):
        """Displays the book's information and current status."""
        print("-----------------------------------")
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"ISBN: {self.isbn}")
        print(f"Genre: {self.genre}")

        if self.available:
            print("Availability: Available")
        else:
            print("Availability: Borrowed")

        print(f"Times borrowed: {self.borrow_count}")
        print(f"Waiting list: {len(self.waiting_list)} member(s)")
        print("-----------------------------------")
