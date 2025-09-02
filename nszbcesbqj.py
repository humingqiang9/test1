
def calcular_media_ponderada(notas, pesos):
    """
    Calcula a média ponderada de uma lista de notas e uma lista de pesos.

    Args:
        notas (list): Uma lista de números representando as notas.
        pesos (list): Uma lista de números representando os pesos correspondentes às notas.

    Returns:
        float: A média ponderada das notas.
        
    Raises:
        ValueError: Se as listas de notas e pesos tiverem tamanhos diferentes,
                    se alguma nota ou peso for negativa, ou se a soma dos pesos for zero.
    """
    if len(notas) != len(pesos):
        raise ValueError("As listas de notas e pesos devem ter o mesmo tamanho.")
        
    if any(nota < 0 for nota in notas):
        raise ValueError("As notas não podem ser negativas.")
        
    if any(peso < 0 for peso in pesos):
        raise ValueError("Os pesos não podem ser negativos.")
        
    soma_pesos = sum(pesos)
    if soma_pesos == 0:
        raise ValueError("A soma dos pesos não pode ser zero.")
        
    soma_ponderada = sum(nota * peso for nota, peso in zip(notas, pesos))
    
    return soma_ponderada / soma_pesos
