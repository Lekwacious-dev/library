class Library:
    def __init__(self):
        self.books = [
            {'title': 'Physics',
                'borrowed': False,

             },
            {'title': 'Chemistry',
             'borrowed': False
             },
            {'title': 'Mathematics',
             'borrowed': False
             },
            {'title': 'Agriculture',
             'borrowed': False}
        ]

    def add_book(self, book):
        self.books.append({"title": book, "borrowed": False})
        print(f'Book "{book}" added successfully!')

    def view_books(self):
        if not self.books:
            print("Library is Empty, No book is available")
        else:
            print("\nAvailable Books:")
            for idx, book in enumerate(self.books, 1):
                status = "Borrowed" if book["borrowed"] else "Available"
                print(f"{idx}. {book['title']} - {status}")

    def borrow_book(self, book_name):
        for book in self.books:
            if book['title'].lower() == book_name.lower() and not book["borrowed"]:
                book["borrowed"] = True
                print(f'You have now borrowed {book_name}.')
                return
            print(f'Sorry, {book_name} is not available or already borrowed.')

    def return_book(self, book_name):
        for book in self.books:
            if book["title"].lower() == book_name.lower() and book["borrowed"]:
                book["borrowed"] = False
                print(f'Thank you for returning the {book_name}.')
                return
        print(f'{book_name} was borrowed')


def main():
    library = Library()
    print("Welcome to the Python Classes and Objects (Book Rental Inventory)")
    while True:
        print('\nOptions: [1] Add Book. [2] View Books. [3] Borrow Book. [4] Return Book. [5] Exit')
        choice = input("Enter your option: ").strip()

        if choice == "1":
            book = input("Enter the book title to add: ").strip()
            library.add_book(book)
        elif choice == "2":
            library.view_books()
        elif choice == "3":
            book = input("Enter the book title to borrow: ").strip()
            library.borrow_book(book)
        elif choice == "4":
            book = input("Enter the book title to return: ").strip()
            library.return_book(book)
        elif choice == "5":
            break
        else:
            print("Invalid Choice! Choose Options: [1] Add Book. [2] View Books. [3] Borrow Book. [4] Return Book. [5] Exit' ")

if __name__ == "__main__":
    main()
