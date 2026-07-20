import uuid
from storage import load_json, save_json

BOOKS_FILE = "books.json"

def add_book(title, author, isbn, category, total_copies=1):
    books = load_json(BOOKS_FILE)

    for book in books:
        if book.get("isbn") == isbn:
            print(f"\nError: Book with ISBN {isbn} already exists.")
            return False

    new_book = {
        "id": str(uuid.uuid4())[:8],
        "title": title.strip(),
        "author": author.strip(),
        "isbn": isbn.strip(),
        "category": category.strip(),
        "total_copies": int(total_copies),
        "available_copies": int(total_copies)
    }

    books.append(new_book)
    save_json(BOOKS_FILE, books)
    print(f"\nBook '{title}' added successfully! (ID: {new_book['id']})")
    return True

def list_books():
    books = load_json(BOOKS_FILE)
    if not books:
        print("\nNo books found in the library.")
        return []
    return books

def search_books(query):
    books = load_json(BOOKS_FILE)
    q = query.strip().lower()
    return [
        b for b in books 
        if q in b['title'].lower() or q in b['author'].lower() or q in b['isbn'].lower()
    ]

def delete_book(book_id):
    books = load_json(BOOKS_FILE)
    filtered_books = [b for b in books if b["id"] != book_id]
    
    if len(books) == len(filtered_books):
        print(f"\nBook ID {book_id} not found.")
        return False

    save_json(BOOKS_FILE, filtered_books)
    print(f"\nBook ID {book_id} deleted successfully.")
    return True

def book_menu():
    while True:
        print("\n=== BOOK MANAGEMENT ===")
        print("1. Add New Book")
        print("2. View All Books")
        print("3. Search Book")
        print("4. Delete Book")
        print("0. Back to Dashboard")
        
        choice = input("\nSelect option: ").strip()

        if choice == "1":
            title = input("Title: ")
            author = input("Author: ")
            isbn = input("ISBN: ")
            category = input("Category: ")
            copies = input("Total Copies (default 1): ") or "1"
            add_book(title, author, isbn, category, int(copies))

        elif choice == "2":
            books = list_books()
            if books:
                print("\n" + "="*70)
                print(f"{'ID':<10} | {'Title':<20} | {'Author':<15} | {'Available':<10}")
                print("="*70)
                for b in books:
                    print(f"{b['id']:<10} | {b['title']:<20} | {b['author']:<15} | {b['available_copies']}/{b['total_copies']}")
                print("="*70)

        elif choice == "3":
            query = input("Search by Title / Author / ISBN: ")
            results = search_books(query)
            if results:
                print(f"\nFound {len(results)} book(s):")
                for b in results:
                    print(f"ID: {b['id']} | Title: {b['title']} | Author: {b['author']}")
            else:
                print("\nNo matching books found.")

        elif choice == "4":
            bid = input("Enter Book ID to delete: ")
            delete_book(bid)

        elif choice == "0":
            break
        else:
            print("\nInvalid choice! Please try again.")