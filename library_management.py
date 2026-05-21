
import json

try:
    with open("books.txt", "r") as file:
        books = json.load(file)


except:
    books = []

def save_data():
    with open("books.txt", "w") as file:
        json.dump(books, file)

# Add Book Function
def add_book():
    book_id = input("Enter Book ID: ")
    book_name = input("Enter Book Name: ")
    author = input("Enter Author Name: ")

    book = {
        "id": book_id,
        "name": book_name,
        "author": author,
        "issued": False
    }

    books.append(book)
    save_data()
    print("Book added successfully!\n")


# Display Books Function
def display_books():
    if len(books) == 0:
        print("No books available.\n")
    else:
        print("\nAvailable Books:")
        for book in books:
            status = "Issued" if book["issued"] else "Available"

            print(f"""
Book ID : {book['id']}
Book Name : {book['name']}
Author : {book['author']}
Status : {status}
-------------------------
""")


# Issue Book Function
def issue_book():
    book_id = input("Enter Book ID to issue: ")

    for book in books:
        if book["id"] == book_id:
            if not book["issued"]:
                book["issued"] = True
                save_data()
                print("Book issued successfully!\n")
            else:
                print("Book already issued.\n")
            return

    print("Book not found.\n")


# Return Book Function
def return_book():
    book_id = input("Enter Book ID to return: ")

    for book in books:
        if book["id"] == book_id:
            if book["issued"]:
                book["issued"] = False
                save_data()
                print("Book returned successfully!\n")
            else:
                print("Book was not issued.\n")
            return

    print("Book not found.\n")


# Search Book Function
def search_book():
    book_name = input("Enter Book Name to search: ")

    found = False

    for book in books:
        if book_name.lower() in book["name"].lower():
            print(f"""
Book ID : {book['id']}
Book Name : {book['name']}
Author : {book['author']}
""")
            found = True

    if not found:
        print("Book not found.\n")


# Main Menu
while True:
    print("""
===== Library Management System =====

1. Add Book
2. Display Books
3. Issue Book
4. Return Book
5. Search Book
6. Exit
""")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_book()

    elif choice == "2":
        display_books()

    elif choice == "3":
        issue_book()

    elif choice == "4":
        return_book()

    elif choice == "5":
        search_book()

    elif choice == "6":
        print("Thank you for using Library Management System!")
        break

    else:
        print("Invalid choice. Please try again.\n")