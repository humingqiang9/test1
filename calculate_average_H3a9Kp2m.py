import random
import string

def generate_random_filename(extension='.py'):
    """Gera um nome de arquivo aleatório com letras e números."""
    characters = string.ascii_letters + string.digits
    filename = ''.join(random.choice(characters) for _ in range(10))
    return filename + extension

def calculate_average(numbers):
    """Calcula a média de uma lista de números."""
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

# Exemplo de uso
if __name__ == '__main__':
    sample_list = [1, 2, 3, 4, 5]
    avg = calculate_average(sample_list)
    print(f"A média da lista {sample_list} é {avg}")
