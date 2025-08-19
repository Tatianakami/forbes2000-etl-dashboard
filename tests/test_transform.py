import os
from extract import extract
from transform import transform

def test_transform():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    test_file = os.path.join(base_dir, "tests", "data", "test_data.csv")
    df = extract(test_file)
    df = transform(df)
    assert "Status" in df.columns
    assert "Revenue_Discounted" in df.columns

