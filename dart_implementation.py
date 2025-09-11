import random
import string


class Dart:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year

    def __str__(self):
        return f"Dart(brand='{self.brand}', year={self.year})"


def generate_random_filename():
    random_string = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
    return f"dart_class_{random_string}.py"


if __name__ == "__main__":
    # Создаем экземпляр класса Dart
    my_dart = Dart("Toyota", 2020)
    print(my_dart)
    
    # Генерируем случайное имя файла
    filename = generate_random_filename()
    print(f"Класс будет сохранен в файл: {filename}")