#!/usr/bin/env python3
import os
import sys
import secrets
import string

def generate_secure_random_prefix(length=8):
    """Gera um prefixo seguro e aleatório."""
    alphabet = string.ascii_lowercase + string.digits
    return ''.join(secrets.choice(alphabet) for _ in range(length)) + "_"

def rename_txt_files(directory=".", prefix=None):
    """
    Renomeia todos os arquivos .txt em um diretório adicionando um prefixo.
    
    Args:
        directory (str): Diretório onde estão os arquivos .txt. Padrão é o diretório atual.
        prefix (str, optional): Prefixo a ser adicionado. Se None, gera um prefixo aleatório.
    """
    # Gera um prefixo aleatório se nenhum for fornecido
    if prefix is None:
        prefix = generate_secure_random_prefix()
        print(f"Prefixo aleatório gerado: {prefix}")
    
    # Verifica se o diretório existe
    if not os.path.exists(directory):
        print(f"Erro: Diretório '{directory}' não encontrado.")
        return
    
    if not os.path.isdir(directory):
        print(f"Erro: '{directory}' não é um diretório.")
        return
    
    # Contadores
    renamed_count = 0
    error_count = 0
    
    # Itera por todos os arquivos no diretório
    for filename in os.listdir(directory):
        # Verifica se é um arquivo .txt e se ainda não possui o prefixo
        if filename.endswith('.txt') and not filename.startswith(prefix):
            old_path = os.path.join(directory, filename)
            new_filename = prefix + filename
            new_path = os.path.join(directory, new_filename)
            
            # Verifica se o novo nome já existe
            if os.path.exists(new_path):
                print(f"Aviso: Arquivo '{new_filename}' já existe. Pulando '{filename}'.")
                continue
            
            # Tenta renomear o arquivo
            try:
                os.rename(old_path, new_path)
                print(f"✓ Renomeado: '{filename}' → '{new_filename}'")
                renamed_count += 1
            except OSError as e:
                print(f"Erro ao renomear '{filename}': {e}")
                error_count += 1
    
    # Resumo da operação
    print(f"\nOperação concluída:")
    print(f"- Arquivos renomeados: {renamed_count}")
    print(f"- Erros: {error_count}")

if __name__ == "__main__":
    # Obtém o diretório do script
    script_dir = os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else "."
    
    # Chama a função principal
    rename_txt_files(script_dir)