class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def __str__(self):
        return f"{self.title} by {self.author} ({self.year})"


# Example usage:
# book = Book("The Great Gatsby", "F. Scott Fitzgerald", 1925)
# print(book)