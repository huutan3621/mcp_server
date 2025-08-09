from server import mcp
import csv
import os

@mcp.tool()
def filter_by_condition(filename: str, column_name: str, condition: str, value: str) -> list:
    """
    Loc ra cac hang dua tren dieu kien.
    Args:
        filename: ten file.
        column_name: ten cot.
        condition: dieu kien so sanh ('>', '<', '=').
        value: gia tri de so sanh.
    Returns:
        Danh sach dap ung du dieu kien.
    """
    filepath = os.path.join("data", filename)

    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File {filename} not exist in folder /data.")

    result = []
    with open(filepath, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            cell_value = row.get(column_name)
            if cell_value is not None:
                try:
                    cell_value = float(cell_value)
                    value = float(value)
                    if condition == '>' and cell_value > value:
                        result.append(row)
                    elif condition == '<' and cell_value < value:
                        result.append(row)
                    elif condition == '=' and cell_value == value:
                        result.append(row)
                except ValueError:
                    pass
    return result