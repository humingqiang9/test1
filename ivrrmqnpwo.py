#!/usr/bin/env python3
import os
import sys
import uuid

def add_prefix_to_txt_files(directory, prefix):
    """
    Renomeia todos os arquivos .txt em um diretório adicionando um prefixo.
    
    Args:
        directory (str): Caminho para o diretório.
        prefix (str): Prefixo a ser adicionado aos nomes dos arquivos.
    """
    try:
        # Listar todos os arquivos no diretório
        files = os.listdir(directory)
        
        # Filtrar apenas os arquivos .txt
        txt_files = [f for f in files if f.endswith('.txt')]
        
        renamed_count = 0
        
        for filename in txt_files:
            old_path = os.path.join(directory, filename)
            new_filename = f"{prefix}{filename}"
            new_path = os.path.join(directory, new_filename)
            
            # Verificar se o novo nome já existe para evitar sobrescrita
            if not os.path.exists(new_path):
                os.rename(old_path, new_path)
                print(f"Renomeado: '{filename}' -> '{new_filename}'")
                renamed_count += 1
            else:
                print(f"Arquivo '{new_filename}' já existe. Pulando '{filename}'.")
        
        print(f"\nTotal de arquivos renomeados: {renamed_count}")
        
    except Exception as e:
        print(f"Ocorreu um erro: {e}")

if __name__ == "__main__":
    # Diretório atual
    current_directory = "."
    
    # Prefixo a ser adicionado
    file_prefix = "pref_"
    
    # Chamar a função para renomear os arquivos
    add_prefix_to_txt_files(current_directory, file_prefix)