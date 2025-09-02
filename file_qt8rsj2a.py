#!/usr/bin/env python3
import os
import time
import random
import string
import argparse
from pathlib import Path

def delete_old_files(directory, days):
    """
    Deleta arquivos com mais de 'days' dias no diretório especificado.
    
    Args:
        directory (str): Caminho do diretório a ser verificado.
        days (int): Número de dias para considerar um arquivo como antigo.
    """
    # Calcular o tempo limite em segundos
    cutoff_time = time.time() - (days * 86400)  # 86400 segundos em um dia
    
    # Contador de arquivos deletados
    deleted_count = 0
    
    # Iterar por todos os arquivos no diretório
    for root, dirs, files in os.walk(directory):
        for file in files:
            file_path = os.path.join(root, file)
            try:
                # Verificar o tempo de modificação do arquivo
                if os.path.getmtime(file_path) < cutoff_time:
                    os.remove(file_path)
                    print(f"Arquivo deletado: {file_path}")
                    deleted_count += 1
            except Exception as e:
                print(f"Erro ao deletar {file_path}: {e}")
    
    print(f"Total de arquivos deletados: {deleted_count}")

def generate_random_filename():
    """Gera um nome de arquivo aleatório com 10 caracteres."""
    characters = string.ascii_lowercase + string.digits
    random_string = ''.join(random.choice(characters) for _ in range(10))
    return f"delete_old_files_{random_string}.py"

def main():
    parser = argparse.ArgumentParser(description="Deletar arquivos antigos")
    parser.add_argument("directory", nargs="?", default=".", 
                        help="Diretório para verificar (padrão: diretório atual)")
    parser.add_argument("-d", "--days", type=int, default=30,
                        help="Número de dias (padrão: 30)")
    
    args = parser.parse_args()
    
    # Verificar se o diretório existe
    if not os.path.isdir(args.directory):
        print(f"Erro: O diretório '{args.directory}' não existe.")
        return
    
    print(f"Deletando arquivos com mais de {args.days} dias em '{args.directory}'...")
    delete_old_files(args.directory, args.days)

if __name__ == "__main__":
    main()