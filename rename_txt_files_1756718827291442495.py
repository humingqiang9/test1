import os
import sys

def rename_txt_files(prefix, directory='.'):
    """
    Renomeia todos os arquivos .txt em um diretório, adicionando um prefixo.
    
    Args:
        prefix (str): O prefixo a ser adicionado aos nomes dos arquivos.
        directory (str): O diretório onde procurar os arquivos .txt. Padrão é o diretório atual.
    """
    # Verifica se o diretório existe
    if not os.path.exists(directory):
        print(f"O diretório {directory} não existe.")
        return
    
    # Lista todos os arquivos no diretório
    files = os.listdir(directory)
    
    # Filtra apenas os arquivos .txt que não começam com o prefixo
    txt_files = [f for f in files if f.endswith('.txt') and not f.startswith(prefix)]
    
    # Renomeia cada arquivo
    for file_name in txt_files:
        old_path = os.path.join(directory, file_name)
        new_name = prefix + file_name
        new_path = os.path.join(directory, new_name)
        
        try:
            os.rename(old_path, new_path)
            print(f"Renomeado: {file_name} -> {new_name}")
        except Exception as e:
            print(f"Erro ao renomear {file_name}: {e}")

if __name__ == "__main__":
    # Verifica se o prefixo foi passado como argumento
    if len(sys.argv) < 2:
        print("Uso: python rename_txt_files.py <prefixo> [diretório]")
        sys.exit(1)
    
    prefix = sys.argv[1]
    directory = sys.argv[2] if len(sys.argv) > 2 else '.'
    
    rename_txt_files(prefix, directory)