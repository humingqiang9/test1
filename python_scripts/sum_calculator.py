def calculate_sum(n):
    """Вычисляет сумму чисел от 1 до n."""
    return n * (n + 1) // 2

if __name__ == "__main__":
    result = calculate_sum(100)
    print(f"Сумма чисел от 1 до 100 равна: {result}")
