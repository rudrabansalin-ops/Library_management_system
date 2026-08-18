class BookNotFoundError(Exception):
    def __init__(self, message="Book not found"):
        self.message = message
        super().__init__(self.message)

class DuplicateBookError(Exception):
    def __init__(self, message="Duplicate book ID"):
        self.message = message
        super().__init__(self.message)

class MemberNotFoundError(Exception):
    def __init__(self, message="Member not found"):
        self.message = message
        super().__init__(self.message)

class DuplicateMemberError(Exception):
    def __init__(self, message="Duplicate member ID"):
        self.message = message
        super().__init__(self.message)

class BookUnavailableError(Exception):
    def __init__(self, message="Book is currently unavailable"):
        self.message = message
        super().__init__(self.message)

class IssueRecordNotFoundError(Exception):
    def __init__(self, message="Issue record not found"):
        self.message = message
        super().__init__(self.message)  
