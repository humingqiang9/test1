#!/bin/bash

# Genera un nombre de archivo aleatorio
nombre_archivo=$(cat /dev/urandom | tr -dc 'a-zA-Z0-9' | fold -w 32 | head -n 1)

# Comprime todos los archivos .txt en un archivo .tar.gz con el nombre aleatorio
tar -czf "${nombre_archivo}.tar.gz" *.txt

echo "Archivos .txt comprimidos en: ${nombre_archivo}.tar.gz"