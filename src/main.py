import pandas as pd
import os
from parsing_rules import extract_text_from_pdf, extract_text_from_docx, extract_text_from_txt, extract_invoice_data

def process_documents_to_excel(folder_path, output_excel_path):
    """
    Main function to process documents, extract data, and save to an Excel file.
    """
    all_data = []

    for filename in os.listdir(folder_path):
        filepath = os.path.join(folder_path, filename)
        
        # Skip directories
        if os.path.isdir(filepath):
            continue

        file_text = ""
        if filename.endswith('.pdf'):
            file_text = extract_text_from_pdf(filepath)
        elif filename.endswith('.docx'):
            file_text = extract_text_from_docx(filepath)
        elif filename.endswith('.txt'):
            file_text = extract_text_from_txt(filepath)
        else:
            print(f"Skipping unsupported file: {filename}")
            continue

        if file_text:
            extracted_data = extract_invoice_data(file_text)
            extracted_data['file_name'] = filename
            all_data.append(extracted_data)

    # Create a Pandas DataFrame from the list of dictionaries
    df = pd.DataFrame(all_data)

    # Ensure the output directory exists
    output_dir = os.path.dirname(output_excel_path)
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # Export the DataFrame to an Excel file
    try:
        df.to_excel(output_excel_path, index=False)
        print(f"✅ Data successfully exported to {output_excel_path}")
    except Exception as e:
        print(f"❌ Error saving to Excel: {e}")

if __name__ == "__main__":
    # Define your folder paths relative to the project root
    documents_folder = 'documents_to_process'
    output_file = 'output/data_entry_output.xlsx'

    # Run the process
    process_documents_to_excel(documents_folder, output_file)