# inspecionar_colunas.py
import pandas as pd

df = pd.read_csv("output/forbes_2000_processed.csv")
print(df.columns.tolist())
