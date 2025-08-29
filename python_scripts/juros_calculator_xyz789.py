import random
import string

def generate_random_filename(extension='.py'):
    """Gera um nome de arquivo aleatório com letras e números."""
    random_str = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
    return f"juros_calculator_{random_str}{extension}"

def calculate_simple_interest(principal, rate, time):
    """
    Calcula o juros simples.

    Args:
        principal (float): O capital inicial.
        rate (float): A taxa de juros (em decimal, e.g., 0.05 para 5%).
        time (float): O tempo (em anos).

    Returns:
        float: O valor dos juros calculados.
    """
    interest = principal * rate * time
    return interest

# Exemplo de uso
if __name__ == "__main__":
    p = 1000.0  # Capital
    r = 0.05    # Taxa de 5%
    t = 2       # Tempo em anos

    juros = calculate_simple_interest(p, r, t)
    print(f"O juros simples para P={p}, R={r}, T={t} é: {juros}")
