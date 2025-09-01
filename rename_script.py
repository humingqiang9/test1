import os

def rename_txt_files(directory, prefix):
  """
  Renomeia todos os arquivos .txt em um diretório, adicionando um prefixo.

  Args:
    directory (str): O caminho para o diretório.
    prefix (str): O prefixo a ser adicionado.
  """
  try:
    # Verifica se o diretório existe
    if not os.path.isdir(directory):
      print(f"Erro: O diretório '{directory}' não existe.")
      return

    # Itera por todos os arquivos no diretório
    for filename in os.listdir(directory):
      # Verifica se o arquivo é um .txt
      if filename.endswith('.txt'):
        # Caminho completo do arquivo antigo e novo
        old_file = os.path.join(directory, filename)
        new_filename = f"{prefix}{filename}"
        new_file = os.path.join(directory, new_filename)

        # Renomeia o arquivo
        os.rename(old_file, new_file)
        print(f"Renomeado: '{filename}' -> '{new_filename}'")

    print("Processo concluído.")

  except Exception as e:
    print(f"Ocorreu um erro: {e}")

# --- Exemplo de uso ---
# Substitua 'caminho/para/seu/diretorio' pelo caminho real
# e 'PREFIXO_' pelo prefixo desejado.
if __name__ == "__main__":
  diretorio_alvo = "."
  prefixo = "OLD_"
  rename_txt_files(diretorio_alvo, prefixo)