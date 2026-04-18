def calculate_totals(data):
    totals = {}
    for row in data:
        category = row.get("Category", "Others")
        amount = row.get("Amount", 0)
        
        if category not in totals:
            totals[category] = 0

        totals[category] += amount

    return totals