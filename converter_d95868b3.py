def dolares_a_euros(dolares, tasa_cambio=0.85):
    """
    Convierte una cantidad en dólares a euros.
    
    :param dolares: Cantidad en dólares a convertir
    :param tasa_cambio: Tasa de cambio dólar-euro (por defecto 0.85)
    :return: Cantidad equivalente en euros
    """
    euros = dolares * tasa_cambio
    return round(euros, 2)

if __name__ == "__main__":
    # Ejemplo de uso
    cantidad_dolares = 100
    cantidad_euros = dolares_a_euros(cantidad_dolares)
    print(f"{cantidad_dolares} dólares equivalen a {cantidad_euros} euros")