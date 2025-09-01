import random
import os

# Генерируем случайное число от 1 до 100
random_number = random.randint(1, 100)
print(f"Сгенерировано случайное число: {random_number}")

# Генерируем случайное имя файла
random_filename = f"script_{random.randint(1000, 9999)}.py"

# Получаем путь к текущему скрипту
current_script_path = os.path.abspath(__file__)

# Читаем содержимое текущего скрипта
with open(current_script_path, 'r', encoding='utf-8') as file:
    script_content = file.read()

# Записываем содержимое в новый файл с случайным именем
with open(random_filename, 'w', encoding='utf-8') as file:
    file.write(script_content)

print(f"Код скрипта сохранен в файл: {random_filename}")