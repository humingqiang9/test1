#!/bin/bash

# Script para criar 5 arquivos vazios
# Autor: Assistant
# Data: $(date)

echo "Criando 5 arquivos vazios..."

# Criando os arquivos vazios
for i in {1..5}
do
    touch "arquivo_vazio_$i.txt"
    echo "Arquivo arquivo_vazio_$i.txt criado."
done

echo "Processo concluído!"