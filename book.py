class Book:
    def __init__(self, BookID, Title, Author, Genre, ISBN, TotalCopies, AvailableCopies):
        self.BookID = BookID
        self.Title = Title
        self.Author = Author
        self.Genre = Genre
        self.ISBN = ISBN
        self.TotalCopies = TotalCopies
        self.AvailableCopies = AvailableCopies

    def to_dict(self):
        """Convert the book object into a dictionary (useful for saving to CSV)."""
        return {
            "BookID": self.BookID,
            "Title": self.Title,
            "Author": self.Author,
            "Genre": self.Genre,
            "ISBN": self.ISBN,
            "TotalCopies": self.TotalCopies,
            "AvailableCopies": self.AvailableCopies
        }

    @classmethod
    def from_dict(cls, data):
            """Create a book object from a dictionary (useful when loading from CSV)."""
            return cls(
                data["BookID"],
                data["Title"],
                data["Author"],
                data["Genre"],
                data["ISBN"],
                int(data["TotalCopies"]),
                int(data["AvailableCopies"])
            )

    def __str__(self):
        """Defines how a book prints — nice for debugging and menu display."""
        return f"{self.BookID} | {self.Title} | {self.Author} | {self.Genre} | ISBN: {self.ISBN} | Total Copies: {self.TotalCopies} | Available Copies: {self.AvailableCopies}"