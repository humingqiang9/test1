class Dart:
    def __init__(self, make, year):
        self.make = make
        self.year = year

    def __str__(self):
        return f"Dart(make='{self.make}', year={self.year})"