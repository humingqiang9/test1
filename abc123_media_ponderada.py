def calcular_media_ponderada(notas, pesos):
    """
    Calcula a média ponderada de uma lista de notas e uma lista de pesos.

    Args:
        notas (list): Lista de notas (números).
        pesos (list): Lista de pesos (números) correspondentes às notas.

    Returns:
        float: A média ponderada das notas.
        
    Raises:
        ValueError: Se as listas de notas e pesos tiverem tamanhos diferentes,
                    se alguma nota ou peso não for um número,
                    ou se a soma dos pesos for zero.
    """
    if len(notas) != len(pesos):
        raise ValueError("As listas de notas e pesos devem ter o mesmo tamanho.")

    if not notas or not pesos: # Checa se as listas estão vazias
        raise ValueError("As listas de notas e pesos não podem estar vazias.")

    soma_produtos = 0
    soma_pesos = 0

    for nota, peso in zip(notas, pesos):
        # Verifica se nota e peso são números (int ou float)
        if not isinstance(nota, (int, float)) or not isinstance(peso, (int, float)):
            raise ValueError("Todos os elementos de 'notas' e 'pesos' devem ser números.")
            
        soma_produtos += nota * peso
        soma_pesos += peso

    if soma_pesos == 0:
        raise ValueError("A soma dos pesos não pode ser zero.")

    return soma_produtos / soma_pesos

# Exemplo de uso:
# notas = [8.5, 7.0, 9.5]
# pesos = [2, 3, 1]
# media = calcular_media_ponderada(notas, pesos)
# print(f"A média ponderada é: {media:.2f}")