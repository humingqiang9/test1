#!/bin/bash

# Genera un nombre de archivo aleatorio usando caracteres alfanuméricos
random_name=$(cat /dev/urandom | tr -dc 'a-zA-Z0-9' | fold -w 32 | head -n 1)

# Define el nombre del archivo de salida
output_file="${random_name}.tar.gz"

# Encuentra todos los archivos .txt en el directorio actual y los comprime
find . -type f -name "*.txt" -print0 | tar -czf "$output_file" --null -T -

# Verifica si el comando tar fue exitoso
if [ $? -eq 0 ]; then
  echo "Compresión exitosa. Archivo creado: $output_file"
else
  echo "Error durante la compresión." >&2
  exit 1
fi