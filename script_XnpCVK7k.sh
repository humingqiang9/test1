#!/bin/bash

# Este script renomeia todos os arquivos .jpeg na pasta atual para .jpg

for file in *.jpeg; do
  if [ -f "$file" ]; then
    mv "$file" "${file%.jpeg}.jpg"
    echo "Renomeado: $file -> ${file%.jpeg}.jpg"
  fi
done

echo "Concluído."