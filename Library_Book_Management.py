# ---------------------------
# Library Book Management System
# ---------------------------

# Initial Data
available_books = {"Harry Potter", "Sherlock Holmes", "Python Basics", "The Alchemist", "Data Science 101"}
issued_books = set()

def display_books():
    """Displays all available and issued books"""
    print("\n Available Books:", available_books)
    print(" Issued Books:", issued_books)

def add_book():
    """Add a new book to the library"""
    book = input("\nEnter the name of the book to add: ").strip()
    if book in available_books:
        print(f" '{book}' already exists in the library!")
    else:
        available_books.add(book)
        print(f" '{book}' has been added to the library.")

def issue_book():
    """Issue a book to a member"""
    book = input("\nEnter the name of the book to issue: ").strip()
    if book in available_books:
        available_books.remove(book)
        issued_books.add(book)
        print(f" '{book}' has been issued successfully.")
    else:
        print(f" '{book}' is not available or already issued.")

def return_book():
    """Return an issued book back to the library"""
    book = input("\nEnter the name of the book to return: ").strip()
    if book in issued_books:
        issued_books.remove(book)
        available_books.add(book)
        print(f" '{book}' has been returned successfully.")
    else:
        print(f" '{book}' was not issued, so it cannot be returned.")

def search_book():
    """Search for a book"""
    book = input("\nEnter the name of the book to search: ").strip()
    if book in available_books:
        print(f" '{book}' is available in the library.")
    elif book in issued_books:
        print(f" '{book}' is currently issued to someone.")
    else:
        print(f" '{book}' is not in the library records.")

def branch_analysis():
    """Find common and unique books between two branches"""
    branch_A = {"Harry Potter", "The Alchemist", "C++ Programming","Java Programming"}
    branch_B = {"Harry Potter", "Python Basics", "Machine Learning","Statistics"}
    
    print("\n Branch A Books:", branch_A)
    print(" Branch B Books:", branch_B)
    
    print("\n Common Books:", branch_A & branch_B)
    print(" Books Unique to Branch A:", branch_A - branch_B)
    print(" Books Unique to Branch B:", branch_B - branch_A)
    print(" All Books (Combined):", branch_A | branch_B)

# ---------------------------
# Menu Driven Program
# ---------------------------
while True:
    print("\n========== Library Menu ==========")
    print("1. Display Books")
    print("2. Add Book")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Search Book")
    print("6. Branch Analysis")
    print("7. Exit")

    choice = input("Enter your choice (1-7): ")

    if choice == "1":
        display_books()
    elif choice == "2":
        add_book()
    elif choice == "3":
        issue_book()
    elif choice == "4":
        return_book()
    elif choice == "5":
        search_book()
    elif choice == "6":
        branch_analysis()
    elif choice == "7":
        print(" Exiting Library System. Goodbye!")
        break
    else:
        print(" Invalid choice! Please enter a number between 1-7.")
