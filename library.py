# Library Database
books = []
issued_books = []

# Add Book
def add_book():
    name = input("Enter the Book Name: ").strip()
    if name:
        books.append(name)
        print(f'"{name}" added successfully')
    else:
        print("Book name cannot be empty")


# Show Available Books
def show_books():
    if len(books) == 0:
        print("No books available")
    else:
        print("\nAvailable Books:")
        for i, book in enumerate(books, start=1):
            print(f"{i}. {book}")
    print("-" * 50)


# Issue Book (number-based selection)
def issue_book():
    if len(books) == 0:
        print("No books available to issue")
        return

    print("\nAvailable Books:")
    for i, book in enumerate(books, start=1):
        print(f"{i}. {book}")

    try:
        choice = int(input("Enter the number of the book to issue: "))

        if 1 <= choice <= len(books):
            selected_book = books.pop(choice - 1)
            issued_books.append(selected_book)
            print(f'"{selected_book}" issued successfully')
        else:
            print("Invalid number")

    except ValueError:
        print("Enter a valid number")


# Return Book (number-based selection)
def return_book():
    if len(issued_books) == 0:
        print("No books to return")
        return

    print("\nIssued Books:")
    for i, book in enumerate(issued_books, start=1):
        print(f"{i}. {book}")

    try:
        choice = int(input("Enter the number of the book to return: "))

        if 1 <= choice <= len(issued_books):
            selected_book = issued_books.pop(choice - 1)
            books.append(selected_book)
            print(f'"{selected_book}" returned successfully')
        else:
            print("Invalid number")

    except ValueError:
        print("Enter a valid number")


# Main Menu
def library():
    while True:
        print("\n===== LIBRARY MENU =====")
        print("1. Add Book")
        print("2. Issue Book")
        print("3. Show Books")
        print("4. Return Book")
        print("5. Exit")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                add_book()
            elif choice == 2:
                issue_book()
            elif choice == 3:
                show_books()
            elif choice == 4:
                return_book()   # FIXED (you missed this earlier)
            elif choice == 5:
                print("Thank you!")
                break
            else:
                print("Invalid choice")

        except ValueError:
            print("Please enter a valid number")


# Run Program
library()