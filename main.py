import random
import string
from media_ponderada import calcular_media_ponderada

def salvar_funcao_com_nome_aleatorio():
    """Gera um nome de arquivo aleatório e salva a função calcular_media_ponderada nele."""
    # Gerar um nome de arquivo aleatório
    letras = string.ascii_lowercase
    nome_arquivo = ''.join(random.choice(letras) for _ in range(10)) + '.py'
    caminho_arquivo = f'/workspace/{nome_arquivo}'
    
    # Conteúdo da função
    conteudo = '''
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
'''
    
    # Salvar a função no novo arquivo
    with open(caminho_arquivo, 'w') as f:
        f.write(conteudo)
        
    print(f"Função salva com sucesso em: {caminho_arquivo}")

# Exemplo de uso
if __name__ == "__main__":
    notas = [8.5, 7.0, 9.5]
    pesos = [2, 3, 1]
    media = calcular_media_ponderada(notas, pesos)
    print(f"A média ponderada é: {media:.2f}")
    
    salvar_funcao_com_nome_aleatorio()