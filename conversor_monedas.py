def dolares_a_euros(dolares, tasa_cambio=0.92):
    """
    Convierte una cantidad de dólares a euros.

    Args:
        dolares (float): La cantidad de dólares a convertir.
        tasa_cambio (float, optional): La tasa de cambio de dólares a euros.
                                     Por defecto es 0.92.

    Returns:
        float: La cantidad equivalente en euros.
    """
    euros = dolares * tasa_cambio
    return euros