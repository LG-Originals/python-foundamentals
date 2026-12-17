def apply_discount(price, discount):
    # Check 3: Validate that price is an int or float (and not a boolean)
    if not isinstance(price, (int, float)) or isinstance(price, bool):
        return "The price should be a number"

    # Check 4: Validate that discount is an int or float (and not a boolean)
    if not isinstance(discount, (int, float)) or isinstance(discount, bool):
        return "The discount should be a number"

    # Check 5: Validate price range
    if price <= 0:
        return "The price should be greater than 0"

    # Check 6: Validate discount range
    if discount < 0 or discount > 100:
        return "The discount should be between 0 and 100"

    # Checks 7-11: Calculate and return the discounted price
    final_price = price - (price * (discount / 100))
    return final_price
