def format_price(price):
    """Format given price in decimal and return its currency form
    
    Keyword arguments:
    price -- price in decimal to be converted
    Return: currency form of price
    """
    return "${:,.2f}".format(price)

def sort_dict(d):
    """Returns sort given dictionary
    
    Keyword arguments:
    d -- dictionary to be sorted
    Return: sort given dictionary
    """
    return dict(sorted(d.items()))
