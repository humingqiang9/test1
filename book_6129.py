class Книга:
    def __init__(self, название, автор, год):
        self.название = название
        self.автор = автор
        self.год = год

    def __str__(self):
        return f"'{self.название}' by {self.автор} ({self.год})"