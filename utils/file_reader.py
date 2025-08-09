import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

def read_csv_summary(filename: str) -> str:
    """
    Doc file csv va tra ve tom tat don gian.
    """
    file_path = DATA_DIR / filename
    df = pd.read_csv(file_path)
    return f"File CSV '{filename}' có {len(df)} hang va {len(df.columns)} cot."

def read_parquet_summary(filename: str) -> str:
    """
    Doc file parquet va tra ve tom tat don gian.
   
    """
    file_path = DATA_DIR / filename
    df = pd.read_parquet(file_path)
    return f"File Parquet '{filename}' có {len(df)} hang va {len(df.columns)} cot."