def calculate_revenue(quantity, price):
    return quantity * price


revenue = calculate_revenue(10, 250)

print("Total Revenue:", revenue)

def calculate_discount(price, discount):
    return price - (price * discount / 100)


discounted_price = calculate_discount(50000, 10)

print("Discounted Price:", discounted_price)