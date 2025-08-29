import os
import random
import string

def generate_random_prefix(length=5):
    """Gera um prefixo aleatório com letras e números"""
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

def rename_txt_files(prefix=None):
    """Renomeia todos os arquivos .txt no diretório atual adicionando um prefixo"""
    # Se nenhum prefixo for fornecido, gera um aleatório
    if prefix is None:
        prefix = generate_random_prefix()
    
    # Obtém a lista de arquivos no diretório atual
    files = os.listdir('.')
    
    # Filtra apenas os arquivos .txt que ainda não têm o prefixo
    txt_files = [f for f in files if f.endswith('.txt') and not f.startswith(prefix)]
    
    renamed_count = 0
    
    # Renomeia cada arquivo
    for filename in txt_files:
        new_filename = f"{prefix}_{filename}"
        try:
            os.rename(filename, new_filename)
            print(f"Renomeado: {filename} -> {new_filename}")
            renamed_count += 1
        except Exception as e:
            print(f"Erro ao renomear {filename}: {e}")
    
    print(f"\nTotal de arquivos renomeados: {renamed_count}")

if __name__ == "__main__":
    # Você pode especificar um prefixo ou deixar em branco para gerar um aleatório
    rename_txt_files()  # Sem prefixo específico (gera um aleatório)
    
    # Exemplo com prefixo específico:
    # rename_txt_files("DOC")