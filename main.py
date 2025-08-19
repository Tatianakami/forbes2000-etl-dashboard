from extract import extract
from transform import transform
from load import load

input_file = "data/Forbes_2000_Companies_2025.csv"
output_file = "output/forbes_2000_processed.csv"

df = extract(input_file)
df = transform(df)
load(df, output_file)
print("Pipeline concluído com sucesso!")
