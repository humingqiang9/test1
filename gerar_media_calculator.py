import random
import string

def generate_random_filename(extension='.py'):
    """Gera um nome de arquivo aleatório com letras minúsculas e dígitos."""
    random_str = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"media_calculator_{random_str}{extension}"

def calculate_average(numbers):
    """Calcula a média de uma lista de números."""
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

# Exemplo de uso
if __name__ == "__main__":
    filename = generate_random_filename()
    print(f"Nome do arquivo gerado: {filename}")

    # Código da função
    function_code = f"""
def calculate_average(numbers):
    \"""Calcula a média de uma lista de números.\"""
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)
"""

    # Salva o código em um arquivo
    with open(filename, 'w') as f:
        f.write(function_code)

    print(f"A função 'calculate_average' foi salva em '{filename}'.")
