from server import mcp
import csv
import os

@mcp.tool()
def append_row(filename: str, row_data: dict) -> bool:
    """
    Them hang moi vao file csv.
    Args:
        filename: Ten file csv.
        row_data: du lieu cua hang, keu la ten cot.
    Returns:
        True neu thanh cong, false neu that bai.
    """
    filepath = os.path.join("data", filename)

    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File {filename} not existed in /data.")

    with open(filepath, 'a', newline='', encoding='utf-8') as csvfile:
        fieldnames = row_data.keys()
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        if os.path.getsize(filepath) == 0:
            writer.writeheader()
        writer.writerow(row_data)
    return True