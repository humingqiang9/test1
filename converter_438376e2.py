def dolares_a_euros(dolares, tasa_cambio=0.85):
    """
    Convierte una cantidad de dólares a euros.
    
    :param dolares: Cantidad en dólares a convertir
    :param tasa_cambio: Tasa de cambio (por defecto 0.85)
    :return: Cantidad equivalente en euros
    """
    return dolares * tasa_cambio

if __name__ == "__main__":
    # Ejemplo de uso
    cantidad_dolares = 100
    euros = dolares_a_euros(cantidad_dolares)
    print(f"{cantidad_dolares} dólares equivalen a {euros:.2f} euros")