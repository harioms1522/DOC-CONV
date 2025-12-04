from pypdf import PdfReader
from langchain_core.tools import tool
import os

reader = PdfReader("docs/test.pdf")

# tools
@tool
def read_pdf(path: str, page: int) -> str:
    """
    We have curated list of docs about our company. You can use this tool to read them.
    the docs are in pdf format.
    docs are located in the 'docs' folder.
    Reads a PDF file and returns the text.
    
    Args:
        path: The path to the PDF file.
        page: The page number to read. index starts from 1
    Returns:
        The text of the PDF file.
    """
    try:   
        path = os.path.join("docs", path)
        reader = PdfReader(path)
        return reader.pages[page-1].extract_text()
    except Exception as e:
        return f"Error reading PDF file: {e}"

@tool
def list_pdf_pages(path: str) -> int:
    """
    Lists the number of pages in a PDF file.
    
    Args:
       path: The path to the PDF file.
    Returns:
         The number of pages in the PDF file.
    """
    try:
        path = os.path.join("docs", path)
        reader = PdfReader(path)
        return len(reader.pages)
    except Exception as e:
        return f"Error reading PDF file: {e}"