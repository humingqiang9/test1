class Книга:
    def __init__(self, название, автор, год):
        self.название = название
        self.автор = автор
        self.год = год

    def __str__(self):
        return f"Книга(название='{self.название}', автор='{self.автор}', год={self.год})"

    def __repr__(self):
        return self.__str__()