def price_to_number(price):
    """Convert price string like '₹54,999' to integer 54999"""

    if not price or price == "Price Not Available":
        return 999999999

    price = str(price)
    price = price.replace("₹", "")
    price = price.replace(",", "")
    price = price.strip()

    try:
        return int(price)
    except ValueError:
        return 999999999


def discount_to_number(discount):
    """Convert discount string like '45% off' to integer 45"""

    if not discount or discount == "Discount Not Available":
        return 0

    discount = str(discount)
    discount = discount.replace("%", "")
    discount = discount.replace("off", "")
    discount = discount.strip()

    try:
        return int(discount)
    except ValueError:
        return 0