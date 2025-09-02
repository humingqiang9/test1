def dollars_to_euros(dollars, exchange_rate=0.92):
    """
    Convierte una cantidad de dólares a euros.

    Args:
        dollars (float): La cantidad de dólares a convertir.
        exchange_rate (float): El tipo de cambio de dólar a euro.
                           Por defecto es 0.92.

    Returns:
        float: La cantidad equivalente en euros.
    """
    return dollars * exchange_rate

# Ejemplo de uso
if __name__ == "__main__":
    amount_in_dollars = 100
    amount_in_euros = dollars_to_euros(amount_in_dollars)
    print(f"{amount_in_dollars} dólares son {amount_in_euros:.2f} euros")