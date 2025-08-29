#!/usr/bin/env python3
import os
import sys
import random
import string

def generate_random_prefix(length=6):
    """Gera um prefixo aleatório com letras minúsculas e números."""
    return ''.join(random.choices(string.ascii_lowercase + string.digits, k=length)) + "_"

def rename_txt_files_with_prefix(directory_path, prefix=None):
    """
    Renomeia todos os arquivos .txt em um diretório adicionando um prefixo.
    
    Args:
        directory_path (str): Caminho para o diretório.
        prefix (str, optional): Prefixo a ser adicionado. Se None, gera um prefixo aleatório.
    """
    # Gera um prefixo aleatório se nenhum for fornecido
    if prefix is None:
        prefix = generate_random_prefix()
        print(f"Usando prefixo aleatório: {prefix}")
    else:
        # Garante que o prefixo termine com underscore
        if not prefix.endswith('_'):
            prefix += '_'
    
    # Verifica se o diretório existe
    if not os.path.isdir(directory_path):
        print(f"Erro: O diretório '{directory_path}' não existe.")
        return
    
    # Lista todos os arquivos no diretório
    try:
        files = os.listdir(directory_path)
    except PermissionError:
        print(f"Erro: Permissão negada para acessar o diretório '{directory_path}'.")
        return
    
    # Filtra apenas os arquivos .txt que ainda não têm o prefixo
    txt_files = [f for f in files if f.endswith('.txt') and not f.startswith(prefix)]
    
    renamed_count = 0
    
    for filename in txt_files:
        old_path = os.path.join(directory_path, filename)
        new_filename = prefix + filename
        new_path = os.path.join(directory_path, new_filename)
        
        # Verifica se o novo arquivo já existe
        if os.path.exists(new_path):
            print(f"Aviso: '{new_filename}' já existe. Pulando '{filename}'.")
            continue
        
        # Tenta renomear o arquivo
        try:
            os.rename(old_path, new_path)
            print(f"Renomeado: '{filename}' -> '{new_filename}'")
            renamed_count += 1
        except OSError as e:
            print(f"Erro ao renomear '{filename}': {e}")
    
    print(f"\nTotal de arquivos renomeados: {renamed_count}")

if __name__ == "__main__":
    # Diretório de trabalho atual
    work_dir = "."
    
    # Prefixo personalizado (opcional)
    custom_prefix = None  # Defina como uma string para usar um prefixo fixo
    
    # Executa a função de renomear arquivos
    rename_txt_files_with_prefix(work_dir, custom_prefix)