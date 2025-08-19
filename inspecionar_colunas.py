import pandas as pd

# Lê o CSV processado
df = pd.read_csv("output/forbes_2000_processed.csv")

# Mostra os nomes das colunas
print("Colunas do DataFrame:")
print(df.columns.tolist())

# Mostra as 10 primeiras linhas
print("\nPrimeiras 10 linhas:")
print(df.head(10))
