def load(df, output_path):
    df.to_csv(output_path, index=False)
    print(f"Dados carregados em {output_path}")
