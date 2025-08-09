from server import mcp
from utils.file_reader import read_csv_summary
@mcp.tool()
def summarize_csv_file(filename: str) -> str:
    """
    Tinh so cot va hang trong file csv.
    """
    return read_csv_summary(filename)