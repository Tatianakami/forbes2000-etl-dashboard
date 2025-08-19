import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from extract import extract
import os

def test_extract():
    test_file = os.path.join("data", "Forbes_2000_Companies_2025.csv")
    df = extract(test_file)
    assert not df.empty
    assert "Sales" in df.columns
