import os
import random
import string

def generate_random_prefix(length=5):
    """Gera um prefixo aleatório com letras e números."""
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

def rename_txt_files(prefix=None, directory='.'):
    """Renomeia todos os arquivos .txt no diretório especificado, adicionando um prefixo.
    
    Args:
        prefix (str, optional): Prefixo a ser adicionado. Se None, gera um prefixo aleatório.
        directory (str): Diretório onde estão os arquivos. Padrão é o diretório atual.
    """
    if prefix is None:
        prefix = generate_random_prefix()
    
    # Adiciona underscore se o prefixo não terminar com um
    if not prefix.endswith('_'):
        prefix += '_'
    
    # Lista todos os arquivos no diretório
    try:
        files = os.listdir(directory)
    except FileNotFoundError:
        print(f"Diretório '{directory}' não encontrado.")
        return
    
    renamed_count = 0
    
    for filename in files:
        # Verifica se é um arquivo .txt
        if filename.endswith('.txt') and not filename.startswith(prefix):
            old_path = os.path.join(directory, filename)
            new_filename = prefix + filename
            new_path = os.path.join(directory, new_filename)
            
            try:
                os.rename(old_path, new_path)
                print(f"Renomeado: '{filename}' -> '{new_filename}'")
                renamed_count += 1
            except OSError as e:
                print(f"Erro ao renomear '{filename}': {e}")
    
    print(f"\nTotal de arquivos renomeados: {renamed_count}")

if __name__ == "__main__":
    # Exemplo de uso com prefixo personalizado
    # rename_txt_files(prefix="DOC_", directory=".")
    
    # Exemplo de uso com prefixo aleatório
    rename_txt_files()