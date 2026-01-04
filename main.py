books = []

def add_book():
    bookid = int(input("Book ID: "))
    name = input("Book Name: ")
    author = input("Author: ")
    books.append({"id": bookid, "name": name, "author": author, "issued": False})
    print("Book added successfully")

def view_books():
    if not books:
        print("No books available")
        return
    print("\nID\tName\tAuthor\tStatus")
    for b in books:
        status = "Issued" if b["issued"] else "Available"
        print(f"{b['id']}\t{b['name']}\t{b['author']}\t{status}")

def update_book():
    bookid = int(input("Enter book ID to update: "))
    for b in books:
        if b["id"] == bookid:
            b["name"] = input("New Book Name: ")
            b["author"] = input("New Author: ")
            print("Book updated")
            return
    print("Book not found")

def delete_book():
    bookid = int(input("Enter book ID to delete: "))
    for b in books:
        if b["id"] == bookid:
            books.remove(b)
            print("Book deleted")
            return
    print("Book not found")

def issue_book():
    bookid = int(input("Enter book ID to issue: "))
    for b in books:
        if b["id"] == bookid:
            if b["issued"]:
                print("Book already issued")
            else:
                b["issued"] = True
                print("Book issued successfully")
            return
    print("Book not found")

def return_book():
    bookid = int(input("Enter book ID to return: "))
    for b in books:
        if b["id"] == bookid:
            if b["issued"]:
                b["issued"] = False
                print("Book returned successfully")
            else:
                print("Book was not issued")
            return
    print("Book not found")

while True:
    print("\n--- Library Management System ---")
    print("1. Add Book")
    print("2. View Books")
    print("3. Update Book")
    print("4. Delete Book")
    print("5. Issue Book")
    print("6. Return Book")
    print("7. Exit")
    
    choice = int(input("Enter choice: "))
    
    if choice == 1:
        add_book()
    elif choice == 2:
        view_books()
    elif choice == 3:
        update_book()
    elif choice == 4:
        delete_book()
    elif choice == 5:
        issue_book()
    elif choice == 6:
        return_book()
    elif choice == 7:
        print("Good bye brother 👋")
        break
    else:
        print("Invalid choice")
