import pandas as pd
import numpy as np

print("Environment Ready")
print(pd.__version__)

df.to_csv("data/raw/earthquake_raw.csv", index=False)

print("Raw data saved successfully")