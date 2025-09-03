def calcula_juros_simples(capital, taxa, tempo):
    """
    Calcula o montante final de um investimento usando juros simples.

    Args:
        capital (float): O valor inicial investido.
        taxa (float): A taxa de juros ao periodo (ex: 0.05 para 5%).
        tempo (int): O numero de periodos.

    Returns:
        float: O montante final (capital + juros).
    """
    juros = capital * taxa * tempo
    montante = capital + juros
    return montante

# Exemplo de uso
if __name__ == "__main__":
    c = 1000.0  # Capital
    i = 0.05    # Taxa de 5% ao mes
    t = 6       # Tempo em meses

    montante_final = calcula_juros_simples(c, i, t)
    print(f"O montante final eh: R$ {montante_final:.2f}")