#!/usr/bin/env python3
"""
Script para mostrar el uso actual de CPU.
"""

import psutil
import time

def get_cpu_usage():
    """Obtiene y muestra el uso actual de CPU."""
    # Obtiene el porcentaje de uso de CPU durante 1 segundo de intervalo
    cpu_percent = psutil.cpu_percent(interval=1)
    return cpu_percent

def main():
    """Función principal del script."""
    print("Monitoreando el uso de CPU. Presiona Ctrl+C para salir.")
    try:
        while True:
            usage = get_cpu_usage()
            print(f"Uso de CPU: {usage}%")
            # Espera 2 segundos antes de la próxima lectura
            time.sleep(2)
    except KeyboardInterrupt:
        print("\nSaliendo...")

if __name__ == "__main__":
    main()