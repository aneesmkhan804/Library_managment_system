import json
import os
import uuid
from datetime import datetime, timedelta
import tkinter as tk
from tkinter import ttk, messagebox

# --- FILE PATHS FOR PERMANENT STORAGE ---
BOOKS_FILE = "books.json"
MEMBERS_FILE = "members.json"
LOANS_FILE = "loans.json"
USERS_FILE = "users.json"


# --- RELIABLE JSON DATA HANDLERS ---
def load_data(filepath):
    """Safely loads JSON data or creates an empty list if file is missing/corrupted."""
    if not os.path.exists(filepath):
        save_data(filepath, [])
        return []
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, list) else []
    except Exception:
        save_data(filepath, [])
        return []

def save_data(filepath, data):
    """Saves dictionary/list data to a local JSON file."""
    try:
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)
    except Exception as e:
        print(f"Error saving data to {filepath}: {e}")

# Initialize default admin account
if not load_data(USERS_FILE):
    save_data(USERS_FILE, [{"username": "admin", "password": "123", "role": "admin"}])


class RealTimeLibraryApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Library Management System Pro")
        self.geometry("1100x700")
        self.configure(bg="#11111B")  # Deep Dark Background

        self.current_user = None

        # Modern Custom Palette
        self.colors = {
            "bg_dark": "#11111B",
            "card_bg": "#1E1E2E",
            "sidebar": "#181825",
            "primary": "#89B4FA",
            "accent": "#CBA6F7",
            "text_light": "#CDD6F4",
            "text_muted": "#A6ADC8",
            "btn_login": "#FAB387",
            "success": "#A6E3A1",
            "danger": "#F38BA8",
            "info": "#74C7EC",
            "input_bg": "#313244",
            "row_alt": "#181825"
        }

        self.setup_custom_styles()

        self.main_container = tk.Frame(self, bg=self.colors["bg_dark"])
        self.main_container.pack(fill="both", expand=True)

        self.show_login_screen()

    def setup_custom_styles(self):
        style = ttk.Style()
        style.theme_use("clam")

        # Treeview (Table) Styling
        style.configure("Treeview", 
                        background=self.colors["card_bg"],
                        foreground=self.colors["text_light"],
                        rowheight=35,
                        fieldbackground=self.colors["card_bg"],
                        bordercolor=self.colors["bg_dark"],
                        borderwidth=0,
                        font=("Segoe UI", 10))

        style.configure("Treeview.Heading", 
                        background=self.colors["primary"], 
                        foreground="#11111B", 
                        relief="flat",
                        font=("Segoe UI", 10, "bold"))

        style.map("Treeview", 
                  background=[("selected", self.colors["accent"])],
                  foreground=[("selected", "#11111B")])

        # Combobox Styling
        style.configure("TCombobox", 
                        fieldbackground=self.colors["input_bg"],
                        background=self.colors["primary"],
                        foreground=self.colors["text_light"],
                        bordercolor=self.colors["input_bg"],
                        arrowcolor=self.colors["text_light"])

    def clear_container(self):
        for widget in self.main_container.winfo_children():
            widget.destroy()

    # ================= LOGIN SCREEN =================
    def show_login_screen(self):
        self.clear_container()

        wrapper = tk.Frame(self.main_container, bg=self.colors["bg_dark"])
        wrapper.place(relx=0.5, rely=0.5, anchor="center")

        card = tk.Frame(wrapper, bg=self.colors["card_bg"], padx=50, pady=40)
        card.pack()

        tk.Label(card, text="📚 LIBRARY SYSTEM", font=("Segoe UI", 22, "bold"), 
                 bg=self.colors["card_bg"], fg=self.colors["primary"]).pack(pady=(0, 5))
        
        tk.Label(card, text="Real-Time Database Portal", font=("Segoe UI", 10), 
                 bg=self.colors["card_bg"], fg=self.colors["text_muted"]).pack(pady=(0, 25))

        tk.Label(card, text="USERNAME", font=("Segoe UI", 9, "bold"), 
                 bg=self.colors["card_bg"], fg=self.colors["text_light"]).pack(anchor="w")
        user_entry = tk.Entry(card, font=("Segoe UI", 11), bg=self.colors["input_bg"], fg="white", bd=0, insertbackground="white")
        user_entry.pack(fill="x", pady=(5, 15), ipady=7)
        user_entry.insert(0, "admin")

        tk.Label(card, text="PASSWORD", font=("Segoe UI", 9, "bold"), 
                 bg=self.colors["card_bg"], fg=self.colors["text_light"]).pack(anchor="w")
        pass_entry = tk.Entry(card, show="*", font=("Segoe UI", 11), bg=self.colors["input_bg"], fg="white", bd=0, insertbackground="white")
        pass_entry.pack(fill="x", pady=(5, 25), ipady=7)
        pass_entry.insert(0, "123")

        def login_action():
            user = user_entry.get().strip()
            pwd = pass_entry.get().strip()
            users = load_data(USERS_FILE)

            for u in users:
                if u.get("username") == user and u.get("password") == pwd:
                    self.current_user = u
                    self.show_dashboard()
                    return

            messagebox.showerror("Error", "Invalid username or password!")

        login_btn = tk.Button(card, text="LOG IN", bg=self.colors["btn_login"], fg="#11111B", 
                              font=("Segoe UI", 11, "bold"), bd=0, command=login_action, cursor="hand2")
        login_btn.pack(fill="x", ipady=8)

        tk.Label(card, text="Made by Anees", font=("Segoe UI", 10, "italic", "bold"), 
                 bg=self.colors["card_bg"], fg=self.colors["accent"]).pack(pady=(25, 0))

    # ================= MAIN DASHBOARD =================
    def show_dashboard(self):
        self.clear_container()

        # Sidebar
        sidebar = tk.Frame(self.main_container, bg=self.colors["sidebar"], width=240)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        tk.Label(sidebar, text="📖 LMS PRO", font=("Segoe UI", 20, "bold"), 
                 bg=self.colors["sidebar"], fg=self.colors["primary"]).pack(pady=(30, 5))
        
        tk.Label(sidebar, text="Made by Anees", font=("Segoe UI", 9, "bold", "italic"), 
                 bg=self.colors["sidebar"], fg=self.colors["accent"]).pack(pady=(0, 30))

        # Main Content Area
        self.content_area = tk.Frame(self.main_container, bg=self.colors["bg_dark"])
        self.content_area.pack(side="right", fill="both", expand=True)

        # Header Bar
        header = tk.Frame(self.content_area, bg=self.colors["card_bg"], height=65)
        header.pack(fill="x")
        header.pack_propagate(False)

        user_name = self.current_user.get("username", "ADMIN").upper() if self.current_user else "ADMIN"
        tk.Label(header, text=f"Welcome back, {user_name} 👋", font=("Segoe UI", 13, "bold"), 
                 bg=self.colors["card_bg"], fg=self.colors["text_light"]).pack(side="left", padx=25)

        logout_btn = tk.Button(header, text="Logout", bg=self.colors["danger"], fg="#11111B", 
                               font=("Segoe UI", 9, "bold"), bd=0, command=self.show_login_screen, cursor="hand2")
        logout_btn.pack(side="right", padx=25, ipadx=14, ipady=5)

        self.body_frame = tk.Frame(self.content_area, bg=self.colors["bg_dark"])
        self.body_frame.pack(fill="both", expand=True)

        # Navigation List
        nav_items = [("Dashboard", self.show_overview), 
                     ("Books Management", self.show_books_view), 
                     ("Members Management", self.show_members_view), 
                     ("Loans & Issues", self.show_loans_view)]

        for label, command in nav_items:
            btn = tk.Button(sidebar, text=f"   {label}", font=("Segoe UI", 11, "bold"), 
                            bg=self.colors["sidebar"], fg=self.colors["text_muted"], bd=0, anchor="w", 
                            command=command, cursor="hand2", activebackground=self.colors["card_bg"], activeforeground=self.colors["primary"])
            btn.pack(fill="x", ipady=12, padx=12, pady=3)

        self.show_overview()

    def clear_body(self):
        for widget in self.body_frame.winfo_children():
            widget.destroy()

    # ================= 1. OVERVIEW PAGE =================
    def show_overview(self):
        self.clear_body()

        container = tk.Frame(self.body_frame, bg=self.colors["bg_dark"], padx=30, pady=30)
        container.pack(fill="both", expand=True)

        tk.Label(container, text="System Statistics Overview", font=("Segoe UI", 18, "bold"), 
                 bg=self.colors["bg_dark"], fg=self.colors["text_light"]).pack(anchor="w", pady=(0, 20))

        cards_frame = tk.Frame(container, bg=self.colors["bg_dark"])
        cards_frame.pack(fill="x")

        b_count = len(load_data(BOOKS_FILE))
        m_count = len(load_data(MEMBERS_FILE))
        l_count = len([l for l in load_data(LOANS_FILE) if l.get("status") == "issued"])

        self.make_stat_card(cards_frame, "Total Books Registered", str(b_count), self.colors["primary"]).pack(side="left", fill="x", expand=True, padx=(0, 10))
        self.make_stat_card(cards_frame, "Total Members Registered", str(m_count), self.colors["success"]).pack(side="left", fill="x", expand=True, padx=5)
        self.make_stat_card(cards_frame, "Active Issued Loans", str(l_count), self.colors["btn_login"]).pack(side="left", fill="x", expand=True, padx=(10, 0))

    def make_stat_card(self, parent, title, value, color):
        card = tk.Frame(parent, bg=self.colors["card_bg"], padx=25, pady=25)
        accent_bar = tk.Frame(card, bg=color, height=4)
        accent_bar.pack(fill="x", side="top", pady=(0, 15))
        
        tk.Label(card, text=title, font=("Segoe UI", 10, "bold"), bg=self.colors["card_bg"], fg=self.colors["text_muted"]).pack(anchor="w")
        tk.Label(card, text=value, font=("Segoe UI", 26, "bold"), bg=self.colors["card_bg"], fg=color).pack(anchor="w", pady=(5, 0))
        return card

    # ================= 2. BOOKS PAGE =================
    def show_books_view(self):
        self.clear_body()

        container = tk.Frame(self.body_frame, bg=self.colors["bg_dark"], padx=30, pady=20)
        container.pack(fill="both", expand=True)

        form = tk.Frame(container, bg=self.colors["card_bg"], padx=20, pady=20)
        form.pack(fill="x", pady=(0, 20))

        tk.Label(form, text="Add New Book Entry", font=("Segoe UI", 13, "bold"), bg=self.colors["card_bg"], fg=self.colors["primary"]).grid(row=0, column=0, columnspan=5, sticky="w", pady=(0, 15))

        tk.Label(form, text="Book Title", font=("Segoe UI", 9, "bold"), bg=self.colors["card_bg"], fg=self.colors["text_muted"]).grid(row=1, column=0, sticky="w")
        e_title = tk.Entry(form, font=("Segoe UI", 10), bg=self.colors["input_bg"], fg="white", bd=0, insertbackground="white")
        e_title.grid(row=2, column=0, padx=(0, 10), pady=(0, 5), ipady=5)

        tk.Label(form, text="Author", font=("Segoe UI", 9, "bold"), bg=self.colors["card_bg"], fg=self.colors["text_muted"]).grid(row=1, column=1, sticky="w")
        e_author = tk.Entry(form, font=("Segoe UI", 10), bg=self.colors["input_bg"], fg="white", bd=0, insertbackground="white")
        e_author.grid(row=2, column=1, padx=10, pady=(0, 5), ipady=5)

        tk.Label(form, text="Copies", font=("Segoe UI", 9, "bold"), bg=self.colors["card_bg"], fg=self.colors["text_muted"]).grid(row=1, column=2, sticky="w")
        e_copies = tk.Entry(form, font=("Segoe UI", 10), bg=self.colors["input_bg"], fg="white", bd=0, insertbackground="white")
        e_copies.grid(row=2, column=2, padx=10, pady=(0, 5), ipady=5)

        tree_card = tk.Frame(container, bg=self.colors["card_bg"], padx=15, pady=15)
        tree_card.pack(fill="both", expand=True)

        tree = ttk.Treeview(tree_card, columns=("ID", "Title", "Author", "Available Stock"), show="headings")
        for c in ("ID", "Title", "Author", "Available Stock"):
            tree.heading(c, text=c)
            tree.column(c, anchor="center", width=150)
        tree.pack(fill="both", expand=True)

        def refresh_table():
            for item in tree.get_children():
                tree.delete(item)
            books = load_data(BOOKS_FILE)
            for idx, b in enumerate(books):
                tag = "even" if idx % 2 == 0 else "odd"
                tree.insert("", "end", values=(b.get("id", ""), b.get("title", ""), b.get("author", ""), f"{b.get('available', 0)} / {b.get('total', 0)}"), tags=(tag,))
            tree.tag_configure("even", background=self.colors["card_bg"])
            tree.tag_configure("odd", background=self.colors["row_alt"])

        def add_book_action():
            t = e_title.get().strip()
            a = e_author.get().strip()
            c = e_copies.get().strip()

            if not t or not a:
                messagebox.showwarning("Validation Error", "Title and Author are required fields!")
                return
            
            copies = int(c) if c.isdigit() else 1

            books = load_data(BOOKS_FILE)
            books.append({
                "id": str(uuid.uuid4())[:6],
                "title": t,
                "author": a,
                "total": copies,
                "available": copies
            })
            save_data(BOOKS_FILE, books)

            e_title.delete(0, tk.END)
            e_author.delete(0, tk.END)
            e_copies.delete(0, tk.END)

            messagebox.showinfo("Success", "New Book Saved Successfully!")
            refresh_table()

        btn_add = tk.Button(form, text="Save Book", bg=self.colors["success"], fg="#11111B", font=("Segoe UI", 9, "bold"), bd=0, command=add_book_action, cursor="hand2")
        btn_add.grid(row=2, column=3, padx=(10, 0), ipady=5, ipadx=15)

        refresh_table()

    # ================= 3. MEMBERS PAGE =================
    def show_members_view(self):
        self.clear_body()

        container = tk.Frame(self.body_frame, bg=self.colors["bg_dark"], padx=30, pady=20)
        container.pack(fill="both", expand=True)

        form = tk.Frame(container, bg=self.colors["card_bg"], padx=20, pady=20)
        form.pack(fill="x", pady=(0, 20))

        tk.Label(form, text="Register New Member", font=("Segoe UI", 13, "bold"), bg=self.colors["card_bg"], fg=self.colors["primary"]).grid(row=0, column=0, columnspan=4, sticky="w", pady=(0, 15))

        tk.Label(form, text="Full Name", font=("Segoe UI", 9, "bold"), bg=self.colors["card_bg"], fg=self.colors["text_muted"]).grid(row=1, column=0, sticky="w")
        e_name = tk.Entry(form, font=("Segoe UI", 10), bg=self.colors["input_bg"], fg="white", bd=0, insertbackground="white")
        e_name.grid(row=2, column=0, padx=(0, 10), pady=(0, 5), ipady=5)

        tk.Label(form, text="Phone Number / Contact", font=("Segoe UI", 9, "bold"), bg=self.colors["card_bg"], fg=self.colors["text_muted"]).grid(row=1, column=1, sticky="w")
        e_contact = tk.Entry(form, font=("Segoe UI", 10), bg=self.colors["input_bg"], fg="white", bd=0, insertbackground="white")
        e_contact.grid(row=2, column=1, padx=10, pady=(0, 5), ipady=5)

        tree_card = tk.Frame(container, bg=self.colors["card_bg"], padx=15, pady=15)
        tree_card.pack(fill="both", expand=True)

        tree = ttk.Treeview(tree_card, columns=("Member ID", "Name", "Contact Details"), show="headings")
        for c in ("Member ID", "Name", "Contact Details"):
            tree.heading(c, text=c)
            tree.column(c, anchor="center", width=200)
        tree.pack(fill="both", expand=True)

        def refresh_table():
            for item in tree.get_children():
                tree.delete(item)
            members = load_data(MEMBERS_FILE)
            for idx, m in enumerate(members):
                tag = "even" if idx % 2 == 0 else "odd"
                tree.insert("", "end", values=(m.get("id", ""), m.get("name", ""), m.get("contact", "")), tags=(tag,))
            tree.tag_configure("even", background=self.colors["card_bg"])
            tree.tag_configure("odd", background=self.colors["row_alt"])

        def add_member_action():
            n = e_name.get().strip()
            c = e_contact.get().strip()

            if not n:
                messagebox.showwarning("Validation Error", "Member Full Name is required!")
                return

            members = load_data(MEMBERS_FILE)
            members.append({
                "id": str(uuid.uuid4())[:6],
                "name": n,
                "contact": c if c else "N/A"
            })
            save_data(MEMBERS_FILE, members)

            e_name.delete(0, tk.END)
            e_contact.delete(0, tk.END)

            messagebox.showinfo("Success", "Member Registered Successfully!")
            refresh_table()

        btn_add = tk.Button(form, text="Save Member", bg=self.colors["success"], fg="#11111B", font=("Segoe UI", 9, "bold"), bd=0, command=add_member_action, cursor="hand2")
        btn_add.grid(row=2, column=2, padx=(10, 0), ipady=5, ipadx=15)

        refresh_table()

    # ================= 4. LOANS & ISSUES PAGE =================
    def show_loans_view(self):
        self.clear_body()

        container = tk.Frame(self.body_frame, bg=self.colors["bg_dark"], padx=30, pady=20)
        container.pack(fill="both", expand=True)

        form = tk.Frame(container, bg=self.colors["card_bg"], padx=20, pady=20)
        form.pack(fill="x", pady=(0, 20))

        tk.Label(form, text="Issue Book To Registered Member", font=("Segoe UI", 13, "bold"), bg=self.colors["card_bg"], fg=self.colors["primary"]).grid(row=0, column=0, columnspan=4, sticky="w", pady=(0, 15))

        # Fetch Data Cleanly
        books = load_data(BOOKS_FILE)
        members = load_data(MEMBERS_FILE)

        # Dictionary Maps for safe identification
        book_map = {f"{b.get('title', 'Unknown')} (ID: {b.get('id', '')})": b for b in books if b.get('available', 0) > 0}
        member_map = {f"{m.get('name', 'Unknown')} (ID: {m.get('id', '')})": m for m in members}

        tk.Label(form, text="Select Available Book", font=("Segoe UI", 9, "bold"), bg=self.colors["card_bg"], fg=self.colors["text_muted"]).grid(row=1, column=0, sticky="w")
        cb_books = ttk.Combobox(form, values=list(book_map.keys()), state="readonly", width=35, font=("Segoe UI", 10))
        cb_books.grid(row=2, column=0, padx=(0, 10), pady=(0, 5), ipady=4)

        tk.Label(form, text="Select Member", font=("Segoe UI", 9, "bold"), bg=self.colors["card_bg"], fg=self.colors["text_muted"]).grid(row=1, column=1, sticky="w")
        cb_members = ttk.Combobox(form, values=list(member_map.keys()), state="readonly", width=35, font=("Segoe UI", 10))
        cb_members.grid(row=2, column=1, padx=10, pady=(0, 5), ipady=4)

        tree_card = tk.Frame(container, bg=self.colors["card_bg"], padx=15, pady=15)
        tree_card.pack(fill="both", expand=True)

        tree = ttk.Treeview(tree_card, columns=("Loan ID", "Book", "Member", "Issue Date", "Due Date", "Status"), show="headings")
        for c in ("Loan ID", "Book", "Member", "Issue Date", "Due Date", "Status"):
            tree.heading(c, text=c)
            tree.column(c, anchor="center", width=140)
        tree.pack(fill="both", expand=True)

        def refresh_table():
            for item in tree.get_children():
                tree.delete(item)
            loans = load_data(LOANS_FILE)
            for idx, l in enumerate(loans):
                tag = "even" if idx % 2 == 0 else "odd"
                tree.insert("", "end", values=(l.get("id", ""), l.get("book_title", ""), l.get("member_name", ""), l.get("issue_date", ""), l.get("due_date", ""), l.get("status", "").upper()), tags=(tag,))
            tree.tag_configure("even", background=self.colors["card_bg"])
            tree.tag_configure("odd", background=self.colors["row_alt"])

        def issue_action():
            selected_b_str = cb_books.get()
            selected_m_str = cb_members.get()

            if not selected_b_str or not selected_m_str:
                messagebox.showwarning("Missing Selection", "Please select both a Book and a Member from lists!")
                return

            target_book = book_map.get(selected_b_str)
            target_member = member_map.get(selected_m_str)

            if target_book and target_member:
                # Update Inventory Stock
                all_books = load_data(BOOKS_FILE)
                for b in all_books:
                    if b.get("id") == target_book.get("id"):
                        b["available"] = max(0, b.get("available", 1) - 1)
                        break

                all_loans = load_data(LOANS_FILE)
                issue_date = datetime.now().strftime("%Y-%m-%d")
                due_date = (datetime.now() + timedelta(days=14)).strftime("%Y-%m-%d")

                all_loans.append({
                    "id": str(uuid.uuid4())[:6],
                    "book_title": target_book.get("title", ""),
                    "member_name": target_member.get("name", ""),
                    "issue_date": issue_date,
                    "due_date": due_date,
                    "status": "issued"
                })

                save_data(BOOKS_FILE, all_books)
                save_data(LOANS_FILE, all_loans)

                messagebox.showinfo("Success", "Book Issued Successfully!")
                self.show_loans_view()  # Refresh whole page to update available stock dropdown

        btn_issue = tk.Button(form, text="Issue Book Now", bg=self.colors["info"], fg="#11111B", font=("Segoe UI", 9, "bold"), bd=0, command=issue_action, cursor="hand2")
        btn_issue.grid(row=2, column=2, padx=(10, 0), ipady=5, ipadx=15)

        refresh_table()


if __name__ == "__main__":
    app = RealTimeLibraryApp()
    app.mainloop()