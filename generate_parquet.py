import pandas as pd
df = pd.read_csv("data/sales.csv")
df.to_parquet("data/sales.parquet", index=False)