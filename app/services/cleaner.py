import re

def clean_text(text):
    text = text.lower()
    
    # replace common patterns
    text = text.replace("and", " ")
    
    # remove numbers & special chars
    text = re.sub(r'[^a-zA-Z\s]', ' ', text)

    # remove extra spaces
    text = re.sub(r'\s+', ' ', text)

    return text.strip()
def clean_transactions(data):
    for row in data:
        row["Description"] = clean_text(row.get("Description", ""))
    return data