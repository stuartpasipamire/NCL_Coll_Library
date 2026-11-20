
from collections import deque


class Book:
    def __init__(self, title, author, isbn, genre):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.genre = genre
        self.available = True
        self.borrow_count = 0

        # Queue for members waiting for this book
        self.waiting_list = deque()

    def display_details(self):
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
