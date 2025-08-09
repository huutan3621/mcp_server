from server import mcp
import csv
import os

@mcp.tool()
def sum_column(filename: str, column_name: str) -> int:
    """
    Tinh tong cac gia tri so nguyen trong mot cot cua file CSV.
    Args:
        filename: Ten file CSV trong thu muc /data (vi du: 'sales.csv')
        column_name: Ten cot de tinh tong (vi du: 'TongTien')
    Returns:
        Tong gia tri cua cot.
    """
    filepath = os.path.join("data", filename)
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File {filename} khong ton tai trong thu muc /data.")
    total = 0
    with open(filepath, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            value = row.get(column_name)
            if value is not None:
                try:
                    total += int(value)
                except ValueError:
                    pass
    return total