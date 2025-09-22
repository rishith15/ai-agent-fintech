def extract_text_from_pdf(pdf_path: str) -> str:
    import pdfplumber

    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() + "\n"
    return text.strip()

def extract_table_from_pdf(pdf_path: str) -> list:
    import pdfplumber

    tables = []
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            tables.extend(page.extract_tables())
    return tables

def save_text_to_file(text: str, output_path: str) -> None:
    with open(output_path, 'w') as file:
        file.write(text)

def save_table_to_csv(table: list, output_path: str) -> None:
    import pandas as pd

    df = pd.DataFrame(table[1:], columns=table[0])
    df.to_csv(output_path, index=False)