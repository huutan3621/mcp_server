from server import mcp
import csv
import os
from collections import defaultdict

@mcp.tool()
def group_by_sum(filename: str, group_column: str, sum_column: str) -> dict:
    """
    Nhom du lieu theo cot va tinh tong so du lieu cua cot so khac.
    Args:
        filename: ten file.
        group_column: cot de nhom lai nhu 'Name'.
        sum_column: mot cot la so de tinh tong vi du nhuw 'Total'.
    Returns:
        tra ve key la ten nhom va gia tri value la tong cua cac gia tri.
    """
    filepath = os.path.join("data", filename)

    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File {filename} not exist in folder /data.")

    grouped_totals = defaultdict(float)
    with open(filepath, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            group_value = row.get(group_column)
            sum_value = row.get(sum_column)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          
            if group_value and sum_value:
                try:
                    grouped_totals[group_value] += float(sum_value)
                except ValueError:
                    pass
    return dict(grouped_totals)