def calcular_media_ponderada(notas, pesos):
    """
    Calcula a média ponderada de uma lista de notas e uma lista de pesos.

    Args:
        notas (list): Uma lista de números representando as notas.
        pesos (list): Uma lista de números representando os pesos correspondentes às notas.

    Returns:
        float: A média ponderada calculada.

    Raises:
        ValueError: Se as listas de notas e pesos tiverem tamanhos diferentes,
                    se estiverem vazias, ou se a soma dos pesos for zero.
    """
    if len(notas) != len(pesos):
        raise ValueError("As listas de notas e pesos devem ter o mesmo tamanho.")
    
    if not notas or not pesos:
        raise ValueError("As listas de notas e pesos não podem estar vazias.")
    
    soma_pesos = sum(pesos)
    if soma_pesos == 0:
        raise ValueError("A soma dos pesos não pode ser zero.")
        
    soma_ponderada = sum(nota * peso for nota, peso in zip(notas, pesos))
    
    return soma_ponderada / soma_pesos