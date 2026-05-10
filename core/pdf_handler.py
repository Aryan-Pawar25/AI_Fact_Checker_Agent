import PyPDF2
import io

def extract_text_from_pdf(pdf_file):
    """
    Extracts text from an uploaded PDF file.
    
    Args:
        pdf_file: A file-like object (e.g., from st.file_uploader)
        
    Returns:
        str: The extracted text content.
    """
    try:
        reader = PyPDF2.PdfReader(pdf_file)
        text = ""
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
        
        extracted_text = text.strip()
        print(f"DEBUG: Extracted {len(extracted_text)} characters from PDF.")
        return extracted_text
    except Exception as e:
        return f"Error extracting PDF: {str(e)}"
