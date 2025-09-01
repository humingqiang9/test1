#!/usr/bin/env python3
"""
Script para renomear arquivos .jpeg para .jpg no diretório atual.
"""

import os
import random
import string

def generate_random_filename(extension):
    """Gera um nome de arquivo aleatório com a extensão especificada."""
    random_name = ''.join(random.choices(string.ascii_letters + string.digits, k=10))
    return f"{random_name}.{extension}"

def rename_jpeg_to_jpg():
    """Renomeia todos os arquivos .jpeg para .jpg no diretório atual."""
    current_dir = os.getcwd()
    print(f"Procurando arquivos .jpeg no diretório: {current_dir}")
    
    renamed_files = 0
    
    for filename in os.listdir(current_dir):
        if filename.lower().endswith('.jpeg'):
            old_path = os.path.join(current_dir, filename)
            # Substitui a extensão .jpeg por .jpg
            new_filename = filename[:-5] + '.jpg'
            new_path = os.path.join(current_dir, new_filename)
            
            try:
                os.rename(old_path, new_path)
                print(f"Renomeado: {filename} -> {new_filename}")
                renamed_files += 1
            except OSError as e:
                print(f"Erro ao renomear {filename}: {e}")
    
    print(f"\nTotal de arquivos renomeados: {renamed_files}")

if __name__ == "__main__":
    rename_jpeg_to_jpg()