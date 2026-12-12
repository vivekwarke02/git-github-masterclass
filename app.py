def calculate_revenue(quantity, price):
    return quantity * price


revenue = calculate_revenue(10, 250)

print("Total Revenue:", revenue)

def calculate_discount(price, discount):
    return price - (price * discount / 100)


discounted_price = calculate_discount(50000, 10)

print("Discounted Price:", discounted_price)

def calculate_tax(amount, tax_rate):
    return amount * tax_rate / 100


tax = calculate_tax(50000, 18)

print("Tax Amount:", tax)