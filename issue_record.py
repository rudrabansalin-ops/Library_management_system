class IssueRecord:
    def __init__(self, issue_id, Bookid, member_id, issue_date, due_date,
                 return_date=None, status="Issued"):
        self.issue_id = issue_id
        self.BookId = Bookid
        self.member_id = member_id
        self.issue_date = issue_date
        self.due_date = due_date
        self.return_date = return_date
        self.status = status

    def to_dict(self):
        return {
            "IssueID": self.issue_id,
            "BookID": self.BookId,
            "MemberID": self.member_id,
            "IssueDate": self.issue_date,
            "DueDate": self.due_date,
            "ReturnDate": self.return_date,
            "Status": self.status
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["IssueID"], data["BookID"], data["MemberID"],
            data["IssueDate"], data["DueDate"],
            data.get("ReturnDate", None), data.get("Status", "Issued")
        )

    def __str__(self):
        return (f"{self.issue_id} | Book: {self.BookId1} | Member: {self.member_id} | "
                f"Issued: {self.issue_date} | Due: {self.due_date} | "
                f"Returned: {self.return_date} | Status: {self.status}")

                