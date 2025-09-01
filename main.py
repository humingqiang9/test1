import random
import string
from media_ponderada_utils import calcular_media_ponderada

def gerar_nome_aleatorio(prefixo="media_pond_", tamanho=8):
    """Gera um nome de arquivo aleatório."""
    letras = string.ascii_lowercase + string.digits
    sufixo = ''.join(random.choice(letras) for _ in range(tamanho))
    return f"{prefixo}{sufixo}.txt"

def salvar_media_ponderada(notas, pesos, caminho_arquivo):
    """Calcula a média ponderada e salva o resultado em um arquivo."""
    try:
        media = calcular_media_ponderada(notas, pesos)
        with open(caminho_arquivo, 'w') as f:
            f.write(f"Notas: {notas}\n")
            f.write(f"Pesos: {pesos}\n")
            f.write(f"Media Ponderada: {media:.2f}\n")
        print(f"Media salva em: {caminho_arquivo}")
    except ValueError as e:
        print(f"Erro ao calcular a media: {e}")

# Exemplo de uso
if __name__ == "__main__":
    # Dados de exemplo
    notas_exemplo = [8.5, 7.0, 9.5, 6.0]
    pesos_exemplo = [2, 1, 3, 1]
    
    # Gera um nome de arquivo aleatório
    nome_arquivo = gerar_nome_aleatorio()
    caminho_completo = f"/workspace/{nome_arquivo}"
    
    # Salva a média ponderada
    salvar_media_ponderada(notas_exemplo, pesos_exemplo, caminho_completo)