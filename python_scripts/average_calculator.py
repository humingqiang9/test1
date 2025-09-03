import random
import string

def generate_random_filename(extension='.py'):
    """Gera um nome de arquivo aleatório com letras e números."""
    random_str = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
    return f"{random_str}{extension}"

def calculate_average(numbers):
    """Calcula a média de uma lista de números."""
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

if __name__ == "__main__":
    # Exemplo de uso
    filename = generate_random_filename()
    print(f"Nome do arquivo gerado: {filename}")

    # Dados de exemplo
    data = [10, 20, 30, 40, 50]
    avg = calculate_average(data)
    print(f"A média dos números {data} é {avg}")

    # Salvar a função em um arquivo
    with open(filename, 'w') as f:
        f.write("def calculate_average(numbers):\n")
        f.write("    \"\"\"Calcula a média de uma lista de números.\"\"\"\n")
        f.write("    if not numbers:\n")
        f.write("        return 0\n")
        f.write("    return sum(numbers) / len(numbers)\n")
