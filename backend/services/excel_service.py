import pandas as pd
from pathlib import Path

DATA_FILE = Path("data/forms_labels_repository.xlsx")


def load_excel():
    try:
        df = pd.read_excel(DATA_FILE)
        return df
    except Exception as e:
        print(f"Error loading Excel: {e}")
        return pd.DataFrame()