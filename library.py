
from book import Book
from member import Member


# ==================================================
# 1. LIBRARY CLASS
# ==================================================

class Library:
    """
    Manages books, members, borrowing, returning,
    fines and waiting lists in the NCL-Coll Library.
    """

    def __init__(self):
        """Initialises dictionaries for books and members."""
        self.books = {}
        self.members = {}

    # --------------------------------------------------
    # 2. BOOK AND MEMBER MANAGEMENT
    # --------------------------------------------------

    def add_book(self, book):
        """Adds a book using its ISBN as the dictionary key."""

        if book.isbn in self.books:
            print("A book with this ISBN already exists.")
            return

        self.books[book.isbn] = book
        print("Book added successfully!")

    def register_member(self, member):
        """Registers a member using their unique member ID."""

        if member.member_id in self.members:
            print("This member ID already exists.")
            return

        self.members[member.member_id] = member
        print("Member registered successfully!")

    def display_books(self):
        """Displays all books stored in the library."""

        print("\n========== ALL BOOKS ==========")

        if not self.books:
            print("No books found.")
            return

        for book in self.books.values():
            book.display_details()

    def display_members(self):
        """Displays all registered library members."""

        print("\n========== ALL MEMBERS ==========")

        if not self.members:
            print("No members registered.")
            return

        for member in self.members.values():
            member.display_details()

    # --------------------------------------------------
    # 3. BOOK SEARCHING
    # --------------------------------------------------

    def search_book(self, search_value, search_by="isbn"):
        """
        Searches for books using ISBN, title, author or genre.

        ISBN uses dictionary lookup: average O(1).
        Other searches use linear search: O(n).
        """

        search_value = search_value.strip()

        if not search_value:
            print("Please enter a search value.")
            return []

        # Search by ISBN using dictionary lookup.
        if search_by == "isbn":
            book = self.books.get(search_value.upper())

            if book:
                print("\nBook found:")
                book.display_details()
                return [book]

            print("Book not found.")
            return []

        # Check that the search option is valid.
        if search_by not in ("title", "author", "genre"):
            print("Invalid search option.")
            return []

        # Linear search through the book records.
        results = []

        for book in self.books.values():

            if search_by == "title":
                match = search_value.lower() in book.title.lower()

            elif search_by == "author":
                match = search_value.lower() in book.author.lower()

            else:
                match = search_value.lower() in book.genre.lower()

            if match:
                results.append(book)

        # Display matching books.
        if results:
            print(f"\n{len(results)} book(s) found:")

            for book in results:
                book.display_details()

        else:
            print("Book not found.")

        return results

    # --------------------------------------------------
    # 4. WAITING LIST MANAGEMENT
    # --------------------------------------------------

    def join_waiting_list(self, book, member_id):
        """
        Adds a member to a book's waiting list.
        The deque maintains First In, First Out (FIFO) order.
        """

        if member_id not in self.members:
            print("Member not found.")
            return

        if member_id in book.waiting_list:
            print("You are already on this book's waiting list.")
            return

        # Add the member to the end of the queue.
        book.waiting_list.append(member_id)

        position = len(book.waiting_list)

        print("Book is currently unavailable.")
        print(f"Member {member_id} added to the waiting list.")
        print(f"Your waiting list position is: {position}")

    # --------------------------------------------------
    # 5. BORROWING BOOKS
    # --------------------------------------------------

    def borrow_book(self, isbn, member_id):
        """Checks availability and records a book borrowing."""

        book = self.books.get(isbn)
        member = self.members.get(member_id)

        if not book:
            print("Book not found.")
            return

        if not member:
            print("Member not found.")
            return

        # If unavailable, add the member to the waiting queue.
        if not book.available:
            self.join_waiting_list(book, member_id)
            return

        # Existing waiting members receive priority.
        if book.waiting_list:
            print("Other members are already waiting for this book.")
            self.join_waiting_list(book, member_id)
            return

        # Update the book and member records.
        book.available = False
        book.borrow_count += 1

        member.borrow_book(book.title)

        print(f"{book.title} added to member borrowing record.")
        print("Book borrowed successfully!")

    # --------------------------------------------------
    # 6. RETURNING BOOKS
    # --------------------------------------------------

    def return_book(self, isbn, member_id):
        """
        Processes a book return and allocates it to the
        next waiting member when the queue is not empty.
        """

        book = self.books.get(isbn)
        member = self.members.get(member_id)

        if not book:
            print("Book not found.")
            return

        if not member:
            print("Member not found.")
            return

        if book.available:
            print("This book is not currently borrowed.")
            return

        if book.title not in member.books_borrowed:
            print("This member has not borrowed this book.")
            return

        # Remove the book from the member's record.
        member.return_book(book.title)

        print(f"{book.title} removed from borrowing record.")

        # Allocate the book to the first waiting member.
        if book.waiting_list:

            next_member_id = book.waiting_list.popleft()
            next_member = self.members.get(next_member_id)

            if next_member:
                next_member.borrow_book(book.title)
                book.available = False
                book.borrow_count += 1

                print("The book has been automatically allocated.")
                print(f"Next member: {next_member.name}")
                print(f"Member ID: {next_member.member_id}")

            else:
                book.available = True
                print("The waiting member could not be found.")

        else:
            book.available = True
            print("Book returned successfully!")

    # --------------------------------------------------
    # 7. FINES MANAGEMENT
    # --------------------------------------------------

    def add_member_fine(self, member_id, amount):
        """Adds a valid fine to a registered member."""

        member = self.members.get(member_id)

        if not member:
            print("Member not found.")
            return

        if amount <= 0:
            print("Fine amount must be greater than zero.")
            return

        member.add_fine(amount)

        print("Fine added successfully.")
        print(f"Total outstanding fine: £{member.fines:.2f}")

    # --------------------------------------------------
    # 8. MOST BORROWED BOOKS
    # --------------------------------------------------

    def most_borrowed_books(self):
        """Sorts books by borrowing count in descending order."""

        print("\n========== MOST BORROWED BOOKS ==========")

        if not self.books:
            print("No books available.")
            return

        sorted_books = sorted(
            self.books.values(),
            key=lambda book: book.borrow_count,
            reverse=True
        )

        for book in sorted_books:
            print(
                f"{book.title} - "
                f"Times borrowed: {book.borrow_count}"
            )


# ==================================================
# 9. CREATE LIBRARY AND SAMPLE RECORDS
# ==================================================

my_library = Library()


# Five sample books with different categories.
sample_books = [
    Book("Introduction to Python", "John Smith", "ISBN001", "Programming"),
    Book("Data Structures", "Robert Green", "ISBN002", "Computing"),
    Book("Introduction to Java Programming", "Mary Jones", "ISBN003", "Technology"),
    Book("Computer Networks", "David Brown", "ISBN004", "Networking"),
    Book("Database Systems", "Sarah Jones", "ISBN005", "Databases")
]

for book in sample_books:
    my_library.add_book(book)


# Sample member.
sample_member = Member("M001", "James Brown")
my_library.register_member(sample_member)


# ==================================================
# 10. MAIN MENU
# ==================================================

def main():
    """Displays the main menu and handles user selections."""

    while True:

        print("\n========== NCL-COLL LIBRARY SYSTEM ==========")
        print("1. Add a book")
        print("2. Register a member")
        print("3. View all books")
        print("4. View all members")
        print("5. Search for a book")
        print("6. Borrow a book")
        print("7. Return a book")
        print("8. Add a member fine")
        print("9. View most borrowed books")
        print("10. Exit")

        choice = input("Enter your choice: ").strip()

        # Add a book.
        if choice == "1":

            print("\n--- ADD A BOOK ---")

            title = input("Enter book title: ")
            author = input("Enter author: ")
            isbn = input("Enter ISBN: ")
            genre = input("Enter genre: ")

            new_book = Book(title, author, isbn, genre)
            my_library.add_book(new_book)

        # Register a member.
        elif choice == "2":

            print("\n--- REGISTER A MEMBER ---")

            member_id = input("Enter member ID: ")
            name = input("Enter member name: ")

            new_member = Member(member_id, name)
            my_library.register_member(new_member)

        # Display all books.
        elif choice == "3":
            my_library.display_books()

        # Display all members.
        elif choice == "4":
            my_library.display_members()

        # Search for a book.
        elif choice == "5":

            print("\n--- SEARCH FOR A BOOK ---")
            print("1. Search by ISBN")
            print("2. Search by Title")
            print("3. Search by Author")
            print("4. Search by Genre")

            search_choice = input("Choose search method: ").strip()

            search_options = {
                "1": "isbn",
                "2": "title",
                "3": "author",
                "4": "genre"
            }

            if search_choice in search_options:

                search_value = input("Enter search value: ")
                search_type = search_options[search_choice]

                my_library.search_book(search_value, search_type)

            else:
                print("Invalid search option. Please select 1 to 4.")

        # Borrow a book.
        elif choice == "6":

            print("\n--- BORROW A BOOK ---")

            isbn = input("Enter book ISBN: ")
            member_id = input("Enter member ID: ")

            my_library.borrow_book(isbn, member_id)

        # Return a book.
        elif choice == "7":

            print("\n--- RETURN A BOOK ---")

            isbn = input("Enter book ISBN: ")
            member_id = input("Enter member ID: ")

            my_library.return_book(isbn, member_id)

        # Add a member fine.
        elif choice == "8":

            print("\n--- ADD A MEMBER FINE ---")

            member_id = input("Enter member ID: ")

            try:
                amount = float(input("Enter fine amount (£): "))
                my_library.add_member_fine(member_id, amount)

            except ValueError:
                print("Please enter a valid amount.")

        # Display most borrowed books.
        elif choice == "9":
            my_library.most_borrowed_books()

        # Exit the application.
        elif choice == "10":

            print("Thank you for using the NCL-Coll Library System.")
            break

        else:
            print("Invalid choice. Please select a number from 1 to 10.")

        input("\nPress Enter to return to the menu...")


# ==================================================
# 11. RUN THE APPLICATION
# ==================================================

if __name__ == "__main__":
    main()
