import pandas as pd
import pytest
from src.parsers.bank_statement_parser import parse

def test_parse_valid_pdf():
    pdf_path = 'tests/sample_valid_statement.pdf'
    expected_columns = ['Date', 'Description', 'Amount', 'Balance']
    
    df = parse(pdf_path)
    
    assert df.shape[1] == len(expected_columns)
    assert all(col in df.columns for col in expected_columns)

def test_parse_invalid_pdf():
    pdf_path = 'tests/sample_invalid_statement.pdf'
    
    with pytest.raises(ValueError):
        parse(pdf_path)

def test_parse_empty_pdf():
    pdf_path = 'tests/sample_empty_statement.pdf'
    df = parse(pdf_path)
    
    assert df.empty

def test_parse_pdf_with_unexpected_format():
    pdf_path = 'tests/sample_unexpected_format.pdf'
    
    with pytest.raises(ValueError):
        parse(pdf_path)