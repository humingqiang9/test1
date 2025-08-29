#!/usr/bin/env python3
# -*- coding: utf-8 -*-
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
    # Ejemplo de uso
    texto_ejemplo = "Hola, este es un ejemplo de cadena con varias palabras."
    numero_palabras = contar_palabras(texto_ejemplo)
    print(f"La cadena '{texto_ejemplo}' tiene {numero_palabras} palabras.")
    
    # Solicitar entrada al usuario
    texto_usuario = input("Ingrese una cadena de texto: ")
    numero_palabras_usuario = contar_palabras(texto_usuario)
    print(f"La cadena ingresada tiene {numero_palabras_usuario} palabras.")