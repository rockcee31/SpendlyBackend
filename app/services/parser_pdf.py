import pdfplumber
import re

def parse_pdf(file):
    
    transactions = []

    with pdfplumber.open(file.file) as pdf:
        text = ""
        for page in pdf.pages:
            text += page.extract_text()

    lines = text.split("\n")
    
    for line in lines:
        if "Paid to" in line or "Paidto" in line: 
            match = re.search(
            r'(Paid\s*to|Paidto)\s*(.*?)\s*(Debit|Credit)?\s*(?:INR|₹)\s*([\d,]+\.?\d*)',
            line
        )

            if match:
                description = match.group(2).strip()
                amount = float(match.group(4).replace(",", ""))

                transactions.append({
                    "Description": description,
                    "Amount": amount
                })


    return transactions
