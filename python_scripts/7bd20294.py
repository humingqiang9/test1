#!/usr/bin/env python3
"""
Script para contar el número de palabras en una cadena.
"""

def contar_palabras(cadena):
    """
    Cuenta el número de palabras en una cadena.
    
    Args:
        cadena (str): La cadena de texto a analizar.
        
    Returns:
        int: El número de palabras en la cadena.
    """
    # Eliminar espacios en blanco al inicio y al final, y dividir por espacios
    palabras = cadena.strip().split()
    return len(palabras)

if __name__ == "__main__":
    # Solicitar al usuario que ingrese una cadena
    texto = input("Ingrese una cadena de texto: ")
    
    # Contar las palabras
    numero_de_palabras = contar_palabras(texto)
    
    # Imprimir el resultado
    print(f"El número de palabras en la cadena es: {numero_de_palabras}")