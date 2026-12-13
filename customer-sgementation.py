
customers = [
    {"name": "Amit", "revenue": 5000},
    {"name": "Neha", "revenue": 7000},
    {"name": "Rahul", "revenue": 3000},
    {"name": "Priya", "revenue": 9000}
]


def classify_customer(revenue):
    if revenue >= 7000:
        return "High"
    elif revenue >= 4000:
        return "Medium"
    else:
        return "Low"


def segment_customers(data):
    results = []

    for customer in data:
        results.append({
            "name": customer["name"],
            "revenue": customer["revenue"],
            "segment": classify_customer(customer["revenue"])
        })

    return results


segmented_customers = segment_customers(customers)

for customer in segmented_customers:
    print(customer)
