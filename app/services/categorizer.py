from models.ml import predict_category_with_confidence

def add_categories(data):
    for row in data:
        desc = row.get("Description", "")
        category, confidence = predict_category_with_confidence(desc)

        row["Category"] = category
        row["Confidence"] = confidence

    return data