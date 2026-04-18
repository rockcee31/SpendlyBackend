import pandas as pd

def parse_csv(file):
    df = pd.read_csv(file.file)

    # Convert to list of dicts
    data = df.to_dict(orient="records")

    return data