import pandas as pd

def extract(file_path):
    df = pd.read_csv(file_path, sep=";")  # CSV separado por ;
    # Padroniza colunas
    df.columns = [c.strip().replace(" ", "_").replace("($B)", "").replace("(", "").replace(")", "") for c in df.columns]
    print(f"Dados extraídos de {file_path}")
    return df
