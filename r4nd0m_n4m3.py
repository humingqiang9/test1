import os

def rename_txt_files(prefix):
    """
    Renomeia todos os arquivos .txt no diretório atual, adicionando um prefixo.
    """
    # Obtém a lista de arquivos no diretório atual
    files = os.listdir('.')

    # Itera sobre os arquivos
    for filename in files:
        # Verifica se o arquivo é um .txt
        if filename.endswith('.txt'):
            # Cria o novo nome com o prefixo
            new_name = f"{prefix}_{filename}"
            # Renomeia o arquivo
            os.rename(filename, new_name)
            print(f"Renomeado: '{filename}' -> '{new_name}'")

if __name__ == "__main__":
    prefixo = input("Digite o prefixo para adicionar aos arquivos .txt: ")
    rename_txt_files(prefixo)