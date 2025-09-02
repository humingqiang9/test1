import random
import string
import os

# Исходный код программы
source_code = """import random

# Генерируем случайное число от 1 до 100
random_number = random.randint(1, 100)
print(f"Сгенерированное случайное число: {random_number}")
"""

# Генерируем случайное имя файла
def generate_random_filename(length=8):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length)) + '.py'

# Получаем случайное имя файла
random_filename = generate_random_filename()

# Записываем код в файл с случайным именем
with open(random_filename, 'w') as f:
    f.write(source_code)

print(f"Программа сохранена в файл с именем: {random_filename}")

# Для демонстрации, мы можем запустить созданный файл
# os.system(f"python {random_filename}")