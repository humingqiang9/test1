#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Скрипт для обработки списка чисел.
Фильтрует четные числа и возводит их в квадрат.
"""

def process_numbers(numbers):
    """
    Фильтрует четные числа из списка и возводит их в квадрат.
    
    Args:
        numbers (list): Список целых чисел.
        
    Returns:
        list: Список квадратов четных чисел.
    """
    # Фильтруем четные числа и возводим их в квадрат
    result = [x**2 for x in numbers if x % 2 == 0]
    return result

def main():
    # Исходный список чисел
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    
    # Обрабатываем список
    result = process_numbers(numbers)
    
    # Выводим результат
    print(f"Исходный список: {numbers}")
    print(f"Четные числа, возведенные в квадрат: {result}")

if __name__ == "__main__":
    main()