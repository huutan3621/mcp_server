from server import mcp
import csv
import os
from datetime import datetime

@mcp.tool()
def filter_by_date_range(filename: str, start_date: str, end_date: str) -> list:
    """
    loc cac hang dua tren thowi gian cua cot PurchaseDate.
    Args:
        filename: ten file.
        start_date: ngay bat dau (YYYY-MM-DD).
        end_date: ngay ket thuc (YYYY-MM-DD).
    Returns:
        Danh sach trong thoi gian da cho
    """
    filepath = os.path.join("data", filename)

    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File {filename} not exist in folder /data.")

    try:
        start = datetime.strptime(start_date, '%Y-%m-%d')
        end = datetime.strptime(end_date, '%Y-%m-%d')
    except ValueError:
        raise ValueError("Date format has to be YYYY-MM-DD.")

    result = []
    with open(filepath, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            purchase_date = row.get('PurchaseDate')
            if purchase_date:
                try:
                    date = datetime.strptime(purchase_date, '%Y-%m-%d')
                    if start <= date <= end:
                        result.append(row)
                except ValueError:
                    pass
    return result