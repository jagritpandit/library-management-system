from library import Library
from book import Book
from member import Member


library = Library()

while True:
    print("\n===== Library Management System =====")
    print("1. Add Book")
    print("2. Add Member")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. Search Book by Title")
    print("6. List Available Books")
    print("7. Save Books")
    print("8. Load Books")
    print("9. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        book_id = input("Book ID: ")
        shelf = input("Shelf: ")
        row = input("Row: ")
        title = input("Title: ")
        author = input("Author: ")
        copies = int(input("Copies: "))

        library.add_book(
            Book(book_id, shelf, row, title, author, copies)
        )
        print("Book added.")

    elif choice == "2":
        member_id = input("Member ID: ")
        name = input("Name: ")
        phone = input("Phone: ")

        library.add_member(
            Member(member_id, name, phone)
        )
        print("Member added.")

    elif choice == "3":
        member_id = input("Member ID: ")
        book_id = input("Book ID: ")

        if library.borrow_book(member_id, book_id):
            print("Book borrowed.")
        else:
            print("Borrow failed.")

    elif choice == "4":
        member_id = input("Member ID: ")
        book_id = input("Book ID: ")

        if library.return_book(member_id, book_id):
            print("Book returned.")
        else:
            print("Return failed.")

    elif choice == "5":
        title = input("Enter title: ")

        books = library.find_books_by_title(title)

        if not books:
            print("No books found.")
        else:
            for book in books:
                print(book.book_id, book.title, book.author)

    elif choice == "6":
        books = library.list_available_books()

        if not books:
            print("No available books.")
        else:
            for book in books:
                print(book.book_id, book.title, book.copies)

    elif choice == "7":
        library.save_books("books.json")
        print("Books saved.")

    elif choice == "8":
        library.load_books("books.json")
        print("Books loaded.")

    elif choice == "9":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")