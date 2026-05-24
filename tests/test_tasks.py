import pytest
import os
import pandas as pd
from tasks.extract import extract_sales_data
from tasks.transform import transform_sales_data
from tasks.validate import validate_output

def test_extract_creates_file():
    path = extract_sales_data(100)
    assert os.path.exists(path)
    df = pd.read_csv(path)
    assert len(df) == 100

def test_extract_has_required_columns():
    path = extract_sales_data(50)
    df = pd.read_csv(path)
    required = ["sale_id","sale_date","product","region","revenue","status"]
    for col in required:
        assert col in df.columns

def test_transform_creates_summary():
    raw_path = extract_sales_data(200)
    out_path = transform_sales_data(raw_path)
    assert os.path.exists(out_path)
    df = pd.read_csv(out_path)
    assert "total_revenue" in df.columns
    assert len(df) > 0

def test_validate_passes_on_clean_data():
    raw_path = extract_sales_data(300)
    out_path = transform_sales_data(raw_path)
    results  = validate_output(out_path)
    failed   = [r for r in results if not r.passed]
    assert len(failed) == 0