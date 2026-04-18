from fastapi import APIRouter, UploadFile, File
from services.parser import parse_csv
from services.cleaner import clean_transactions
from services.parser_pdf import parse_pdf
from services.categorizer import add_categories
from services.analytics import calculate_totals

router = APIRouter()



@router.post("/upload")
async def upload(file: UploadFile = File(...)):

    if file.filename.endswith(".csv"):
        data = parse_csv(file)

    elif file.filename.endswith(".pdf"):
        data = parse_pdf(file)

    else:
        return {"error": "Unsupported file type"}

    cleaned_data = clean_transactions(data)
    categorized_data = add_categories(cleaned_data)

    totals = calculate_totals(categorized_data)
 
    return {
        "transactions": categorized_data,
        "totals": totals
    }
