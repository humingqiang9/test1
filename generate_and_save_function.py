import random
import string


def generate_random_filename(extension='.py'):
    """Gera um nome de arquivo aleatório com letras e números."""
    random_str = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
    return f"media_calculator_{random_str}{extension}"

def calculate_average(numbers):
    """Calcula a média de uma lista de números."""
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

# Exemplo de uso
if __name__ == "__main__":
    # Gera um nome de arquivo aleatório
    filename = generate_random_filename()
    print(f"Nome do arquivo gerado: {filename}")

    # Define a função de cálculo de média
    def calculate_average(numbers):
        if not numbers:
            return 0
        return sum(numbers) / len(numbers)

    # Código da função
    function_code = f'''
def calculate_average(numbers):
    """Calcula a média de uma lista de números."""
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)
'''

    # Salva a função em um arquivo
    with open(filename, 'w') as f:
        f.write(function_code)

    print(f"A função 'calculate_average' foi salva em '{filename}'.")