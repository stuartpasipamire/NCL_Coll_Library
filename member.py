
class Member:
    """
    Represents a registered member of the NCL-Coll Library.
    Stores member details, borrowed books and outstanding fines.
    """

    def __init__(self, member_id, name):
        """Initialises a member with an ID, name and empty records."""
        self.member_id = member_id
        self.name = name
        self.books_borrowed = []
        self.fines = 0.0

    def display_details(self):
        """Displays the member's details, borrowed books and fines."""
        print("-----------------------------------")
        print(f"Member ID: {self.member_id}")
        print(f"Name: {self.name}")
        print(f"Books borrowed: {self.books_borrowed}")
        print(f"Outstanding fines: £{self.fines:.2f}")
        print("-----------------------------------")

    def borrow_book(self, book_title):
        """Adds a borrowed book to the member's borrowing record."""
        self.books_borrowed.append(book_title)

    def return_book(self, book_title):
        """Removes a returned book from the member's borrowing record."""
        if book_title in self.books_borrowed:
            self.books_borrowed.remove(book_title)
            return True
        return False

    def add_fine(self, amount):
        """Adds a fine if the amount is greater than zero."""
        if amount > 0:
            self.fines += amount
            return True
        return False
