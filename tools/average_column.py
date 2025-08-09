from server import mcp
import csv
import os

@mcp.tool()
def average_column(filename: str, column_name: str) -> float:
    """
    Tinh gai tri trung binh cua cot so trong file CSV.
    Args:
        filename: ten file.
        column_name: ten cot.
    Returns:
        gia tri trung binh.
    """
    filepath = os.path.join("data", filename)

    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File {filename} not exist in folder /data.")

    total = 0
    count = 0
    with open(filepath, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            value = row.get(column_name)
            if value is not None:
                try:
                    total += float(value)
                    count += 1
                except ValueError:
                    pass
    return total / count if count > 0 else 0