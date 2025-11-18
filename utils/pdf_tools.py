from pdf2image import convert_from_path
from PIL import Image
from config import PDF_DPI

def pdf_to_image(pdf_path: str) -> Image.Image:
    pages = convert_from_path(pdf_path, dpi=PDF_DPI)
    return pages[0]
