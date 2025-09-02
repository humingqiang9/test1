

def calcular_media_ponderada(notas, pesos):
    """
    Calcula a média ponderada de uma lista de notas e pesos.
    
    Args:
        notas (list): Lista de notas (números).
        pesos (list): Lista de pesos (números) correspondentes às notas.
        
    Returns:
        float: A média ponderada das notas.
        
    Raises:
        ValueError: Se as listas tiverem tamanhos diferentes ou estiverem vazias.
    """
    if len(notas) != len(pesos):
        raise ValueError("As listas de notas e pesos devem ter o mesmo tamanho.")
    
    if len(notas) == 0:
        raise ValueError("As listas de notas e pesos não podem estar vazias.")
    
    soma_produtos = sum(nota * peso for nota, peso in zip(notas, pesos))
    soma_pesos = sum(pesos)
    
    if soma_pesos == 0:
        raise ValueError("A soma dos pesos não pode ser zero.")
    
    return soma_produtos / soma_pesos

# Exemplo de uso
if __name__ == "__main__":
    # Exemplo de notas e pesos
    notas_exemplo = [8.5, 7.0, 9.5, 6.0]
    pesos_exemplo = [2, 1, 3, 1]
    
    try:
        media = calcular_media_ponderada(notas_exemplo, pesos_exemplo)
        print(f"Notas: {notas_exemplo}")
        print(f"Pesos: {pesos_exemplo}")
        print(f"Média ponderada: {media:.2f}")
    except ValueError as e:
        print(f"Erro: {e}")

