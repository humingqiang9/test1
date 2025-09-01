import os
import time
import random
import string

def generate_random_filename(extension=".py"):
    """Gera um nome de arquivo aleatório com letras e números"""
    random_name = ''.join(random.choices(string.ascii_letters + string.digits, k=10))
    return random_name + extension

def delete_old_files(directory, days=30):
    """Deleta arquivos no diretório especificado que têm mais de 'days' dias"""
    # Calcula o tempo limite em segundos (dias * segundos por dia)
    cutoff_time = time.time() - (days * 86400)
    
    # Contador de arquivos deletados
    deleted_count = 0
    
    # Itera por todos os arquivos no diretório
    for filename in os.listdir(directory):
        file_path = os.path.join(directory, filename)
        
        # Verifica se é um arquivo (não diretório)
        if os.path.isfile(file_path):
            # Obtém o tempo de modificação do arquivo
            file_mod_time = os.path.getmtime(file_path)
            
            # Se o arquivo é mais antigo que o limite, deleta
            if file_mod_time < cutoff_time:
                try:
                    os.remove(file_path)
                    print(f"Arquivo deletado: {filename}")
                    deleted_count += 1
                except Exception as e:
                    print(f"Erro ao deletar {filename}: {e}")
    
    print(f"Total de arquivos deletados: {deleted_count}")

if __name__ == "__main__":
    # Diretório atual
    current_directory = "."
    
    # Chama a função para deletar arquivos com mais de 30 dias
    delete_old_files(current_directory, 30)
    
    # Gera um nome aleatório para este próprio script
    random_name = generate_random_filename()
    print(f"Este script poderia ser salvo como: {random_name}")