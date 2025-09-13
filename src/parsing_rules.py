import fitz # PyMuPDF for PDF
import docx
import re
import os

def extract_text_from_pdf(pdf_path):
    """
    Extracts text from a PDF file.
    """
    try:
        doc = fitz.open(pdf_path)
        text = ""
        for page in doc:
            text += page.get_text()
        return text
    except Exception as e:
        print(f"Error processing PDF {pdf_path}: {e}")
        return ""

def extract_text_from_docx(docx_path):
    """
    Extracts text from a Word document (.docx).
    """
    try:
        doc = docx.Document(docx_path)
        full_text = [para.text for para in doc.paragraphs]
        return '\n'.join(full_text)
    except Exception as e:
        print(f"Error processing DOCX {docx_path}: {e}")
        return ""

def extract_text_from_txt(txt_path):
    """
    Extracts text from a plain text file.
    """
    try:
        with open(txt_path, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        print(f"Error processing TXT {txt_path}: {e}")
        return ""

def extract_invoice_data(text):
    """
    Extracts specific data points from the raw text using regular expressions.
    This is the core NLP/rule-based part.
    """
    data = {
        'invoice_number': None,
        'invoice_date': None,
        'total_amount': None
    }

    # Regex for Invoice Number (e.g., "INV-12345" or "Invoice #12345")
    inv_num_pattern = re.compile(r'(?:Invoice|INV|Ref|#|INVOICE NO\.)\s*[:#]?\s*([a-zA-Z0-9-]+)', re.IGNORECASE)
    match = inv_num_pattern.search(text)
    if match:
        data['invoice_number'] = match.group(1).strip()

    # Regex for Date (e.g., "DD/MM/YYYY" or "Month DD, YYYY")
    date_pattern = re.compile(r'(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})|(\b(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|Jul(?:y)?|Aug(?:ust)?|Sep(?:tember)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)[a-z]* \d{1,2}, \d{4})', re.IGNORECASE)
    match = date_pattern.search(text)
    if match:
        data['invoice_date'] = match.group().strip()

    # Regex for Total Amount (e.g., "$125.50" or "Total: 125.50")
    total_pattern = re.compile(r'(?:Total|Amount Due|Balance)\s*[:]?\s*(?:€|\$|Rs\.?)\s*([\d\.,]+)', re.IGNORECASE)
    match = total_pattern.search(text)
    if match:
        data['total_amount'] = match.group(1).replace(',', '').strip()

    return data