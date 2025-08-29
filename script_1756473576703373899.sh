#!/bin/bash

# Este script renomeia todos os arquivos .jpeg no diretório atual para .jpg

for file in *.jpeg; do
  # Verifica se o arquivo existe (para evitar erros se não houver .jpeg)
  if [ -f "$file" ]; then
    # Extrai o nome base do arquivo (sem a extensão)
    basename="${file%.jpeg}"
    # Renomeia o arquivo
    mv "$file" "${basename}.jpg"
    echo "Renomeado: $file -> ${basename}.jpg"
  fi
done

echo "Concluído."