def calcula_juros_simples(capital, taxa, tempo):
    """
    Calcula o valor dos juros simples.
    
    Args:
        capital (float): O valor do capital inicial.
        taxa (float): A taxa de juros (em decimal, por exemplo, 0.05 para 5%).
        tempo (int): O tempo em períodos.
        
    Returns:
        float: O valor dos juros simples.
    """
    juros = capital * taxa * tempo
    return juros

# Exemplo de uso:
# capital = 1000  # R$ 1000,00
# taxa = 0.05     # 5% ao mês
# tempo = 6       # 6 meses
# juros = calcula_juros_simples(capital, taxa, tempo)
# print(f"Juros simples: R$ {juros:.2f}")