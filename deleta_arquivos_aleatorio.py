import os
import time
import random
import string

def deletar_arquivos_antigos(diretorio, dias=30):
    """
    Deleta arquivos no diretório especificado que têm mais de 'dias' dias.
    
    Args:
        diretorio (str): Caminho do diretório a ser verificado.
        dias (int): Número de dias para considerar um arquivo como antigo. Padrão é 30.
    """
    # Calcular o tempo limite em segundos (dias * segundos por dia)
    tempo_limite = time.time() - (dias * 24 * 60 * 60)
    
    # Listar todos os arquivos no diretório
    try:
        arquivos = os.listdir(diretorio)
    except FileNotFoundError:
        print(f"Diretório não encontrado: {diretorio}")
        return
    except PermissionError:
        print(f"Permissão negada para acessar o diretório: {diretorio}")
        return
    
    deletados = 0
    
    for arquivo in arquivos:
        caminho_arquivo = os.path.join(diretorio, arquivo)
        
        # Verificar se é um arquivo (não diretório)
        if os.path.isfile(caminho_arquivo):
            # Obter o tempo de modificação do arquivo
            tempo_modificacao = os.path.getmtime(caminho_arquivo)
            
            # Se o arquivo é mais antigo que o limite, deletar
            if tempo_modificacao < tempo_limite:
                try:
                    os.remove(caminho_arquivo)
                    print(f"Arquivo deletado: {caminho_arquivo}")
                    deletados += 1
                except PermissionError:
                    print(f"Permissão negada para deletar: {caminho_arquivo}")
                except Exception as e:
                    print(f"Erro ao deletar {caminho_arquivo}: {e}")
    
    print(f"Total de arquivos deletados: {deletados}")

def gerar_nome_aleatorio(prefixo="script", extensao=".py"):
    """
    Gera um nome de arquivo aleatório.
    
    Args:
        prefixo (str): Prefixo para o nome do arquivo.
        extensao (str): Extensão do arquivo.
        
    Returns:
        str: Nome de arquivo gerado aleatoriamente.
    """
    # Gerar uma string aleatória de 8 caracteres
    random_str = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
    return f"{prefixo}_{random_str}{extensao}"

# Exemplo de uso
if __name__ == "__main__":
    # Diretório atual
    diretorio_atual = "."
    
    # Gerar nome aleatório para este script
    nome_arquivo = gerar_nome_aleatorio("deleta_arquivos", ".py")
    print(f"Este script será salvo como: {nome_arquivo}")
    
    # Deletar arquivos com mais de 30 dias no diretório atual
    deletar_arquivos_antigos(diretorio_atual, 30)