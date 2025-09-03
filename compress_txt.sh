#!/bin/bash

# Generar un nombre de archivo aleatorio
random_name=$(cat /dev/urandom | tr -dc 'a-zA-Z0-9' | fold -w 32 | head -n 1)

# Comprimir todos los archivos .txt en un archivo .tar.gz
tar -czf "${random_name}.tar.gz" *.txt

echo "Archivos .txt comprimidos en ${random_name}.tar.gz"