import random
import string


def generate_random_filename(extension=".py"):
    """Gera um nome de arquivo aleatório com letras e números."""
    random_str = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
    return f"script_{random_str}{extension}"

def calculate_average(numbers):
    """Calcula a média de uma lista de números."""
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

# Exemplo de uso
if __name__ == "__main__":
    sample_list = [10, 20, 30, 40, 50]
    avg = calculate_average(sample_list)
    print(f"A média da lista {sample_list} é {avg}")