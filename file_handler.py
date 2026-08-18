import csv
from book import Book
from member import Member
from issue_record import IssueRecord

BOOKS_FILE = "books.csv"
MEMBERS_FILE = "members.csv"
RECORDS_FILE = "issue_records.csv"

BOOK_FIELDS = ["BookID", "Title", "Author", "Genre", "ISBN", "TotalCopies", "AvailableCopies"]
MEMBER_FIELDS = ["MemberID", "Name", "Age", "Email", "Phone", "JoinDate", "MembershipType"]
RECORD_FIELDS = ["IssueID", "BookID", "MemberID", "IssueDate", "DueDate", "ReturnDate", "Status"]


def load_books():
    books = []
    try:
        with open(BOOKS_FILE, "r", newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                books.append(Book.from_dict(row))
    except FileNotFoundError:
        print(f"No existing file found at {BOOKS_FILE} — starting with an empty list.")
    return books


def save_books(books):
    with open(BOOKS_FILE, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=BOOK_FIELDS)
        writer.writeheader()
        for book in books:
            writer.writerow(book.to_dict())


def load_members():
    members = []
    try:
        with open(MEMBERS_FILE, "r", newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                members.append(Member.from_dict(row))
    except FileNotFoundError:
        print(f"No existing file found at {MEMBERS_FILE} — starting with an empty list.")
    return members


def save_members(members):
    with open(MEMBERS_FILE, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=MEMBER_FIELDS)
        writer.writeheader()
        for member in members:
            writer.writerow(member.to_dict())


def load_records():
    records = []
    try:
        with open(RECORDS_FILE, "r", newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                records.append(IssueRecord.from_dict(row))
    except FileNotFoundError:
        print(f"No existing file found at {RECORDS_FILE} — starting with an empty list.")
    return records


def save_records(records):
    with open(RECORDS_FILE, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=RECORD_FIELDS)
        writer.writeheader()
        for record in records:
            writer.writerow(record.to_dict())