
from book import Book
from member import Member


class Library:

    def __init__(self):
        self.books = {}
        self.members = {}

    # Add a book
    def add_book(self, book):
        if book.isbn in self.books:
            print("A book with this ISBN already exists.")
            return

        self.books[book.isbn] = book
        print("Book added successfully!")

    # Register a member
    def register_member(self, member):
        if member.member_id in self.members:
            print("This member ID already exists.")
            return

        self.members[member.member_id] = member
        print("Member registered successfully!")

    # Display all books
    def display_books(self):
        print("\n========== ALL BOOKS ==========")

        if not self.books:
            print("No books found.")
            return

        for book in self.books.values():
            book.display_details()

    # Display all members
    def display_members(self):
        print("\n========== ALL MEMBERS ==========")

        if not self.members:
            print("No members registered.")
            return

        for member in self.members.values():
            member.display_details()

    # Search for a book using ISBN
    def search_book(self, isbn):
        book = self.books.get(isbn)

        if book:
            print("\nBook found:")
            book.display_details()
            return book

        print("Book not found.")
        return None

    # Add a member to the waiting list
    def join_waiting_list(self, book, member_id):

        if member_id not in self.members:
            print("Member not found.")
            return

        if member_id in book.waiting_list:
            print("You are already on this book's waiting list.")
            return

        if member_id in book.waiting_list:
            return

        book.waiting_list.append(member_id)

        position = len(book.waiting_list)

        print("Book is currently unavailable.")
        print(f"Member {member_id} added to the waiting list.")
        print(f"Your waiting list position is: {position}")

    # Borrow a book
    def borrow_book(self, isbn, member_id):

        book = self.books.get(isbn)
        member = self.members.get(member_id)

        if not book:
            print("Book not found.")
            return

        if not member:
            print("Member not found.")
            return

        if not book.available:
            self.join_waiting_list(book, member_id)
            return

        if book.waiting_list:
            print("Other members are already waiting for this book.")
            self.join_waiting_list(book, member_id)
            return

        book.available = False
        book.borrow_count += 1

        member.borrow_book(book.title)

        print(f"{book.title} added to member borrowing record.")
        print("Book borrowed successfully!")

    # Return a book
    def return_book(self, isbn, member_id):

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

        member.return_book(book.title)

        print(f"{book.title} removed from borrowing record.")

        # Automatically allocate the book to the next member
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

    # Add a fine to a member
    def add_member_fine(self, member_id, amount):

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

    # Display most borrowed books
    def most_borrowed_books(self):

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


# Create the library
my_library = Library()


# Sample books
sample_books = [
    Book("Introduction to Python", "John Smith", "ISBN001", "Computing"),
    Book("Data Structures", "Robert Green", "ISBN002", "Computing"),
    Book("Introduction to Java Programming", "Mary Jones", "ISBN003", "Computing"),
    Book("Computer Networks", "David Brown", "ISBN004", "Technology"),
    Book("Database Systems", "Sarah Jones", "ISBN005", "Computing")
]

for book in sample_books:
    my_library.add_book(book)


# Sample member
sample_member = Member("M001", "James Brown")
my_library.register_member(sample_member)


# Main menu
def main():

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

        if choice == "1":

            print("\n--- ADD A BOOK ---")

            title = input("Enter book title: ")
            author = input("Enter author: ")
            isbn = input("Enter ISBN: ")
            genre = input("Enter genre: ")

            new_book = Book(title, author, isbn, genre)
            my_library.add_book(new_book)

        elif choice == "2":

            print("\n--- REGISTER A MEMBER ---")

            member_id = input("Enter member ID: ")
            name = input("Enter member name: ")

            new_member = Member(member_id, name)
            my_library.register_member(new_member)

        elif choice == "3":

            my_library.display_books()

        elif choice == "4":

            my_library.display_members()

        elif choice == "5":

            print("\n--- SEARCH FOR A BOOK ---")

            isbn = input("Enter ISBN to search: ")
            my_library.search_book(isbn)

        elif choice == "6":

            print("\n--- BORROW A BOOK ---")

            isbn = input("Enter book ISBN: ")
            member_id = input("Enter member ID: ")

            my_library.borrow_book(isbn, member_id)

        elif choice == "7":

            print("\n--- RETURN A BOOK ---")

            isbn = input("Enter book ISBN: ")
            member_id = input("Enter member ID: ")

            my_library.return_book(isbn, member_id)

        elif choice == "8":

            print("\n--- ADD A MEMBER FINE ---")

            member_id = input("Enter member ID: ")

            try:
                amount = float(input("Enter fine amount (£): "))
                my_library.add_member_fine(member_id, amount)

            except ValueError:
                print("Please enter a valid amount.")

        elif choice == "9":

            my_library.most_borrowed_books()

        elif choice == "10":

            print("Thank you for using the NCL-Coll Library System.")
            break

        else:

            print("Invalid choice. Please select a number from 1 to 10.")

        input("\nPress Enter to return to the menu...")


if __name__ == "__main__":
    main()
