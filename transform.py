def transform(df):
    # Exemplo: cria coluna Status e Revenue_Discounted
    if 'Sales' in df.columns:
        df['Revenue_Discounted'] = df['Sales'] * 0.9
    df['Status'] = 'Pending'
    print("Transformações aplicadas")
    return df
