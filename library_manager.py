from book import Book
from member import Member
from exceptions import BookNotFoundError, DuplicateBookError, MemberNotFoundError, DuplicateMemberError,BookUnavailableError, IssueRecordNotFoundError
from datetime import date, timedelta
from issue_record import IssueRecord



class BookManager:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        for b in self.books:
            if b.book_id == book.book_id:
                raise DuplicateBookError(f"Book ID {book.book_id} already exists.")
        self.books.append(book)

    def get_book(self, book_id):
        for b in self.books:
            if b.book_id == book_id:
                return b
        raise BookNotFoundError(f"No book found with ID {book_id}.")

    def update_book(self, book_id, **kwargs):
        book = self.get_book(book_id)
        for key, value in kwargs.items():
            if not hasattr(book, key):
                raise AttributeError(f"Book has no attribute '{key}'")
            if hasattr(book, key):
                setattr(book, key, value)
        return book

    def delete_book(self, book_id):
        book = self.get_book(book_id)
        self.books.remove(book)

    def get_all_books(self):
        return self.books

    def search_by_title(self, keyword):
        keyword = keyword.lower()
        return [b for b in self.books if keyword in b.title.lower()]

    def filter_by_genre(self, genre):
        return [b for b in self.books if b.genre.lower() == genre.lower()]

    def filter_by_author(self, author):
        return [b for b in self.books if author.lower() in b.author.lower()]


class MemberManager:
    def __init__(self):
        self.members = []

    def add_member(self, member):
        for m in self.members:
            if m.member_id == member.member_id:
                raise DuplicateMemberError(f"Member ID {member.member_id} already exists.")
        self.members.append(member)

    def get_member(self, member_id):
        for m in self.members:
            if m.member_id == member_id:
                return m
        raise MemberNotFoundError(f"No member found with ID {member_id}.")

    def update_member(self, member_id, **kwargs):
        member = self.get_member(member_id)
        for key, value in kwargs.items():
            if hasattr(member, key):
                setattr(member, key, value)
        return member

    def delete_member(self, member_id):
        member = self.get_member(member_id)
        self.members.remove(member)

    def get_all_members(self):
        return self.members

    def search_by_name(self, keyword):
        keyword = keyword.lower()
        return [m for m in self.members if keyword in m.name.lower()]

    def filter_by_membership_type(self, membership_type):
        return [m for m in self.members if m.membership_type.lower() == membership_type.lower()]



ISSUE_PERIOD_DAYS = 7


class IssueManager:
    def __init__(self, book_manager, member_manager):
        self.book_manager = book_manager
        self.member_manager = member_manager
        self.records = []
        self._next_issue_num = 1

    def issue_book(self, book_id, member_id):
        book = self.book_manager.get_book(book_id)      # raises BookNotFoundError if missing
        self.member_manager.get_member(member_id)        # raises MemberNotFoundError if missing

        if book.available_copies <= 0:
            raise BookUnavailableError(f"No copies of '{book.title}' are currently available.")

        issue_id = f"ISS{3000 + self._next_issue_num}"
        self._next_issue_num += 1
        issue_date = date.today().isoformat()
        due_date = (date.today() + timedelta(days=ISSUE_PERIOD_DAYS)).isoformat()

        record = IssueRecord(issue_id, book_id, member_id, issue_date, due_date)
        self.records.append(record)

        book.available_copies -= 1
        return record

    def return_book(self, issue_id):
        record = self._get_open_record(issue_id)
        book = self.book_manager.get_book(record.book_id)
        record.return_date = date.today().isoformat()
        record.status = "Returned" if record.return_date <= record.due_date else "Returned Late"
        book.available_copies += 1
        return record

    def _get_open_record(self, issue_id):
        for r in self.records:
            if r.issue_id == issue_id and r.status == "Issued":
                return r
        raise IssueRecordNotFoundError(f"No active issue record found with ID {issue_id}.")

    def get_all_records(self):
        return self.records

    def get_records_by_member(self, member_id):
        return [r for r in self.records if r.member_id == member_id]

    def get_overdue_records(self):
        today = date.today().isoformat()
        return [r for r in self.records if r.status == "Issued" and r.due_date < today]