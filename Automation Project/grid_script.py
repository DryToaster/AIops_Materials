import pandas as pd
import numpy as np
from gridstatusio import GridStatusClient
import os
from dotenv import load_dotenv

load_dotenv()

key = os.getenv("GRIDKEY")
print(key)

client = GridStatusClient(key)
# Fetch data as pandas DataFrame
df = client.get_dataset(
  dataset="ercot_as_prices",
  start="2025-06-06",
  end="2025-08-06",
  timezone="market",
)

df.head()