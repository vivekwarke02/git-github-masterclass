customers = [
    {"name": "Amit", "revenue": 5000},
    {"name": "Neha", "revenue": 7000},
    {"name": "Rahul", "revenue": 4000}
]

def total_revenue(data):
    return sum(customer["revenue"] for customer in data)


print("Customer Revenue:", total_revenue(customers))