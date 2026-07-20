from book_management import book_menu
from members import member_menu
from loans import loan_menu

def show_dashboard(user):
    while True:
        print(f"\n==============================")
        print(f" Welcome, {user['username'].upper()} ({user.get('role', 'User')})")
        print(f"==============================")
        print("1. Manage Books")
        print("2. Manage Members")
        print("3. Manage Loans")
        print("0. Logout")

        choice = input("\nEnter choice: ").strip()

        if choice == "1":
            book_menu()
        elif choice == "2":
            member_menu()
        elif choice == "3":
            loan_menu()
        elif choice == "0":
            print("\nLogging out...")
            break
        else:
            print("\nInvalid choice!")