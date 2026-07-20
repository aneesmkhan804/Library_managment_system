class Book:
    def __init__(self, book_id, title, author, isbn, category, total_copies, available_copies=None):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.isbn = isbn
        self.category = category
        self.total_copies = int(total_copies)
        self.available_copies = int(available_copies) if available_copies is not None else int(total_copies)

    def to_dict(self):
        return {
            "id": self.book_id,
            "title": self.title,
            "author": self.author,
            "isbn": self.isbn,
            "category": self.category,
            "total_copies": self.total_copies,
            "available_copies": self.available_copies
        }


class Member:
    def __init__(self, member_id, name, email, phone):
        self.member_id = member_id
        self.name = name
        self.email = email
        self.phone = phone

    def to_dict(self):
        return {
            "id": self.member_id,
            "name": self.name,
            "email": self.email,
            "phone": self.phone
        }


class Loan:
    def __init__(self, loan_id, book_id, book_title, member_id, member_name, issue_date, due_date, status="issued", return_date=None):
        self.loan_id = loan_id
        self.book_id = book_id
        self.book_title = book_title
        self.member_id = member_id
        self.member_name = member_name
        self.issue_date = issue_date
        self.due_date = due_date
        self.status = status
        self.return_date = return_date

    def to_dict(self):
        return {
            "id": self.loan_id,
            "book_id": self.book_id,
            "book_title": self.book_title,
            "member_id": self.member_id,
            "member_name": self.member_name,
            "issue_date": self.issue_date,
            "due_date": self.due_date,
            "status": self.status,
            "return_date": self.return_date
        }


class User:
    def __init__(self, username, password, role="admin"):
        self.username = username
        self.password = password
        self.role = role

    def to_dict(self):
        return {
            "username": self.username,
            "password": self.password,
            "role": self.role
        }