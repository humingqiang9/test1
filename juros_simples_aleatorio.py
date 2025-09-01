def calcula_juros_simples(capital, taxa, tempo):
    """
    Calcula o montante final usando juros simples.

    Args:
        capital (float): O capital inicial.
        taxa (float): A taxa de juros (em decimal, e.g., 0.05 para 5%).
        tempo (int): O tempo (em anos).

    Returns:
        float: O montante final.
    """
    juros = capital * taxa * tempo
    montante = capital + juros
    return montante