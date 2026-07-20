import uuid
from storage import load_json, save_json

MEMBERS_FILE = "members.json"

def add_member(name, email, phone):
    members = load_json(MEMBERS_FILE)

    for member in members:
        if member.get("email") == email:
            print(f"\nError: Member with email '{email}' already exists.")
            return False

    new_member = {
        "id": str(uuid.uuid4())[:8],
        "name": name.strip(),
        "email": email.strip(),
        "phone": phone.strip()
    }

    members.append(new_member)
    save_json(MEMBERS_FILE, members)
    print(f"\nMember '{name}' added successfully! (ID: {new_member['id']})")
    return True

def list_members():
    members = load_json(MEMBERS_FILE)
    if not members:
        print("\nNo members found in the system.")
        return []
    return members

def search_members(query):
    members = load_json(MEMBERS_FILE)
    q = query.strip().lower()
    return [
        m for m in members 
        if q in m['name'].lower() or q in m['email'].lower() or q in m['id'].lower()
    ]

def delete_member(member_id):
    members = load_json(MEMBERS_FILE)
    filtered_members = [m for m in members if m["id"] != member_id]

    if len(members) == len(filtered_members):
        print(f"\nMember ID '{member_id}' not found.")
        return False

    save_json(MEMBERS_FILE, filtered_members)
    print(f"\nMember ID '{member_id}' deleted successfully.")
    return True

def member_menu():
    while True:
        print("\n=== MEMBER MANAGEMENT ===")
        print("1. Add New Member")
        print("2. View All Members")
        print("3. Search Member")
        print("4. Delete Member")
        print("0. Back to Dashboard")

        choice = input("\nSelect option: ").strip()

        if choice == "1":
            name = input("Name: ")
            email = input("Email: ")
            phone = input("Phone: ")
            add_member(name, email, phone)

        elif choice == "2":
            members = list_members()
            if members:
                print("\n" + "="*70)
                print(f"{'ID':<10} | {'Name':<20} | {'Email':<25} | {'Phone':<15}")
                print("="*70)
                for m in members:
                    print(f"{m['id']:<10} | {m['name']:<20} | {m['email']:<25} | {m['phone']:<15}")
                print("="*70)

        elif choice == "3":
            query = input("Search by Name / Email / ID: ")
            results = search_members(query)
            if results:
                print(f"\nFound {len(results)} member(s):")
                for m in results:
                    print(f"ID: {m['id']} | Name: {m['name']} | Email: {m['email']}")
            else:
                print("\nNo matching members found.")

        elif choice == "4":
            mid = input("Enter Member ID to delete: ")
            delete_member(mid)

        elif choice == "0":
            break
        else:
            print("\nInvalid choice! Please try again.")