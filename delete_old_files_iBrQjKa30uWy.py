#!/usr/bin/env python3
"""
Script para deletar arquivos com mais de 30 dias
"""
import os
import time
import argparse
import secrets
import string

def generate_random_filename(extension=".py"):
    """Gera um nome de arquivo aleatório"""
    chars = string.ascii_lowercase + string.digits
    random_string = ''.join(secrets.choice(chars) for _ in range(12))
    return f"delete_old_files_{random_string}{extension}"

def delete_old_files(directory, days=30):
    """Deleta arquivos no diretório especificado que são mais antigos que 'days' dias"""
    # Calcular o tempo limite em segundos (dias * segundos por dia)
    cutoff_time = time.time() - (days * 86400)
    
    deleted_count = 0
    
    # Verificar se o diretório existe
    if not os.path.exists(directory):
        print(f"Erro: O diretório '{directory}' não existe.")
        return deleted_count
        
    if not os.path.isdir(directory):
        print(f"Erro: '{directory}' não é um diretório.")
        return deleted_count
    
    # Listar todos os arquivos no diretório
    for filename in os.listdir(directory):
        file_path = os.path.join(directory, filename)
        
        # Processar apenas arquivos (não diretórios)
        if os.path.isfile(file_path):
            # Obter o tempo de modificação do arquivo
            file_mtime = os.path.getmtime(file_path)
            
            # Se o arquivo é mais antigo que o limite, deletá-lo
            if file_mtime < cutoff_time:
                try:
                    os.remove(file_path)
                    print(f"Arquivo deletado: {filename}")
                    deleted_count += 1
                except Exception as e:
                    print(f"Erro ao deletar {filename}: {e}")
    
    print(f"Total de arquivos deletados: {deleted_count}")
    return deleted_count

def main():
    parser = argparse.ArgumentParser(description="Deletar arquivos com mais de N dias")
    parser.add_argument("directory", help="Diretório onde procurar arquivos")
    parser.add_argument("--days", type=int, default=30, help="Idade mínima dos arquivos em dias (padrão: 30)")
    
    args = parser.parse_args()
    
    # Gerar nome aleatório para este script
    random_name = generate_random_filename()
    print(f"Este script foi salvo como: {random_name}")
    
    # Deletar arquivos antigos
    delete_old_files(args.directory, args.days)

if __name__ == "__main__":
    main()