# app/pdf_extracter.py
import fitz  # PyMuPDF

def extract_text_with_page_numbers(file_path):
    """
    Extracts text from PDF along with page numbers.
    Returns a combined string like: "Page 1: ... Page 2: ..."
    """
    content = ""
    try:
        with fitz.open(file_path) as doc:
            for page_num, page in enumerate(doc, start=1):
                text = page.get_text()
                content += f"\n--- Page {page_num} ---\n{text}\n"
    except Exception as e:
        print(f"[ERROR] PDF Extraction: {e}")
    return content.strip()

