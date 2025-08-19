import os
import pandas as pd
from extract import extract
from transform import transform
from load import load

def test_load(tmp_path):
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    test_file = os.path.join(base_dir, "tests", "data", "test_data.csv")
    df = extract(test_file)
    df = transform(df)
    
    output_file = tmp_path / "output.csv"
    load(df, output_file)
    
    loaded_df = pd.read_csv(output_file)
    assert "Status" in loaded_df.columns
    assert "Revenue_Discounted" in loaded_df.columns
