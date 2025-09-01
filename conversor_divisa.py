def dolares_a_euros(dolares, tasa_cambio=0.92):
    """Convierte una cantidad de dólares a euros usando una tasa de cambio.

    Args:
        dolares (float): La cantidad de dólares a convertir.
        tasa_cambio (float, optional): La tasa de cambio de dólar a euro.
                                     Por defecto es 0.92.

    Returns:
        float: La cantidad equivalente en euros.
    """
    euros = dolares * tasa_cambio
    return euros

# Ejemplo de uso
if __name__ == "__main__":
    cantidad_dolares = 100
    cantidad_euros = dolares_a_euros(cantidad_dolares)
    print(f"{cantidad_dolares} dólares equivalen a {cantidad_euros:.2f} euros.")