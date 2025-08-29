def dollars_to_euros(dollars, exchange_rate=0.85):
    """
    Convert dollars to euros.
    
    :param dollars: Amount in dollars (float or int)
    :param exchange_rate: Exchange rate from dollars to euros (default is 0.85)
    :return: Amount in euros (float)
    """
    return dollars * exchange_rate

# Example usage:
# euros = dollars_to_euros(100)
# print(f"100 dollars is {euros} euros")