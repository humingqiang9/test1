import random
import string

def generate_random_filename(extension=".py"):
    """Генерирует случайное имя файла заданной длины."""
    length = 10
    characters = string.ascii_letters + string.digits
    random_name = ''.join(random.choice(characters) for _ in range(length))
    return random_name + extension

def sort_numbers(numbers):
    """Сортирует список чисел по возрастанию."""
    return sorted(numbers)

def main():
    # Пример списка чисел для сортировки
    numbers = [64, 34, 25, 12, 22, 11, 90, 5, 77, 30]
    print(f"Исходный список: {numbers}")
    
    sorted_numbers = sort_numbers(numbers)
    print(f"Отсортированный список: {sorted_numbers}")
    
    # Генерируем случайное имя файла
    filename = generate_random_filename()
    filepath = f"/workspace/python_scripts/{filename}"
    
    # Создаем содержимое файла
    file_content = f"""
def sort_numbers(numbers):
    return sorted(numbers)

# Пример использования
numbers = {numbers}
sorted_numbers = sort_numbers(numbers)
print("Отсортированные числа:", sorted_numbers)
"""
    
    # Записываем содержимое в файл
    with open(filepath, 'w') as f:
        f.write(file_content)
    
    print(f"Скрипт сохранен в файл: {filepath}")

if __name__ == "__main__":
    main()