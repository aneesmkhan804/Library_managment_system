import uuid
from datetime import datetime, timedelta
from storage import load_json, save_json

LOANS_FILE = "loans.json"
BOOKS_FILE = "books.json"
MEMBERS_FILE = "members.json"

def issue_book(book_id, member_id, days=14):
    books = load_json(BOOKS_FILE)
    members = load_json(MEMBERS_FILE)
    loans = load_json(LOANS_FILE)

    book = next((b for b in books if b["id"] == book_id), None)
    if not book:
        print(f"\nError: Book ID '{book_id}' not found.")
        return False

    if book["available_copies"] <= 0:
        print(f"\nError: Book '{book['title']}' is currently out of stock.")
        return False

    member = next((m for m in members if m["id"] == member_id), None)
    if not member:
        print(f"\nError: Member ID '{member_id}' not found.")
        return False

    issue_date = datetime.now().strftime("%Y-%m-%d")
    due_date = (datetime.now() + timedelta(days=days)).strftime("%Y-%m-%d")

    new_loan = {
        "id": str(uuid.uuid4())[:8],
        "book_id": book_id,
        "book_title": book["title"],
        "member_id": member_id,
        "member_name": member["name"],
        "issue_date": issue_date,
        "due_date": due_date,
        "status": "issued"
    }

    book["available_copies"] -= 1
    save_json(BOOKS_FILE, books)

    loans.append(new_loan)
    save_json(LOANS_FILE, loans)

    print(f"\nBook '{book['title']}' successfully issued to '{member['name']}'! (Due: {due_date})")
    return True

def return_book(loan_id):
    loans = load_json(LOANS_FILE)
    books = load_json(BOOKS_FILE)

    loan = next((l for l in loans if l["id"] == loan_id and l["status"] == "issued"), None)
    if not loan:
        print(f"\nError: Active loan ID '{loan_id}' not found.")
        return False

    loan["status"] = "returned"
    loan["return_date"] = datetime.now().strftime("%Y-%m-%d")

    for book in books:
        if book["id"] == loan["book_id"]:
            book["available_copies"] += 1
            break

    save_json(BOOKS_FILE, books)
    save_json(LOANS_FILE, loans)

    print(f"\nBook '{loan['book_title']}' returned successfully!")
    return True

def list_loans(active_only=True):
    loans = load_json(LOANS_FILE)
    if active_only:
        loans = [l for l in loans if l["status"] == "issued"]

    if not loans:
        print("\nNo loans found.")
        return []

    return loans

def loan_menu():
    while True:
        print("\n=== LOAN MANAGEMENT ===")
        print("1. Issue Book")
        print("2. Return Book")
        print("3. View Active Loans")
        print("4. View Loan History")
        print("0. Back to Dashboard")

        choice = input("\nSelect option: ").strip()

        if choice == "1":
            book_id = input("Enter Book ID: ").strip()
            member_id = input("Enter Member ID: ").strip()
            issue_book(book_id, member_id)

        elif choice == "2":
            loan_id = input("Enter Loan ID to return: ").strip()
            return_book(loan_id)

        elif choice == "3":
            loans = list_loans(active_only=True)
            if loans:
                print("\n" + "="*85)
                print(f"{'Loan ID':<10} | {'Book Title':<20} | {'Member Name':<18} | {'Due Date':<12}")
                print("="*85)
                for l in loans:
                    print(f"{l['id']:<10} | {l['book_title']:<20} | {l['member_name']:<18} | {l['due_date']:<12}")
                print("="*85)

        elif choice == "4":
            loans = list_loans(active_only=False)
            if loans:
                print("\n" + "="*95)
                print(f"{'Loan ID':<10} | {'Book Title':<20} | {'Member Name':<18} | {'Status':<10} | {'Due Date':<12}")
                print("="*95)
                for l in loans:
                    print(f"{l['id']:<10} | {l['book_title']:<20} | {l['member_name']:<18} | {l['status']:<10} | {l['due_date']:<12}")
                print("="*95)

        elif choice == "0":
            break
        else:
            print("\nInvalid choice! Please try again.")