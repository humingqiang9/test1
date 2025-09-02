class Book:
    """A class representing a Book."""

    def __init__(self, title, author, year):
        """Initializes a Book object.

        Args:
            title (str): The title of the book.
            author (str): The author of the book.
            year (int): The year the book was published.
        """
        self.title = title
        self.author = author
        self.year = year

    def __str__(self):
        """Returns a string representation of the object."""
        return f"'{self.title}' by {self.author} ({self.year})"

    def __repr__(self):
        """Returns a string representation of the object for debugging."""
        return f"Book(title='{self.title}', author='{self.author}', year={self.year})"