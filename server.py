from mcp.server.fastmcp import FastMCP

mcp = FastMCP("mcp_server")

# Import tools
import tools.append_row
import tools.average_column
import tools.csv_tools
import tools.filter_by_condition
import tools.filter_by_date_range
import tools.group_by_sum
import tools.parquet_tools
import tools.sum_column

# Entry point
if __name__ == "__main__":
    mcp.run()
