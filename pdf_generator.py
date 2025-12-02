import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.utils import simpleSplit
from reportlab.lib.colors import grey

def create_pdf(text: str, filename: str) -> str:
    """
    Generates a PDF with the given text, a watermark, and page numbers.
    Saves it to the static directory.
    Returns the relative path to the file.
    """
    
    # Ensure static directory exists
    static_dir = "static"
    if not os.path.exists(static_dir):
        os.makedirs(static_dir)
        
    filepath = os.path.join(static_dir, filename)
    c = canvas.Canvas(filepath, pagesize=letter)
    width, height = letter
    
    # Text settings
    font_name = "Helvetica"
    font_size = 12
    margin = 72
    text_width = width - 2 * margin
    y_position = height - margin
    
    # Split text into lines
    lines = []
    for paragraph in text.split('\n'):
        lines.extend(simpleSplit(paragraph, font_name, font_size, text_width))
        
    page_num = 1
    
    def draw_watermark_and_page_num(c, page_num):
        # Watermark
        c.saveState()
        c.setFont("Helvetica-Bold", 60)
        c.setFillColor(grey, alpha=0.2)
        c.translate(width / 2, height / 2)
        c.rotate(45)
        c.drawCentredString(0, 0, "Sahil")
        c.restoreState()
        
        # Page Number
        c.saveState()
        c.setFont("Helvetica", 10)
        c.drawCentredString(width / 2, 30, f"Page {page_num}")
        c.restoreState()

    # Draw first page template
    draw_watermark_and_page_num(c, page_num)
    c.setFont(font_name, font_size)
    
    for line in lines:
        if y_position < margin:
            c.showPage()
            page_num += 1
            draw_watermark_and_page_num(c, page_num)
            c.setFont(font_name, font_size)
            y_position = height - margin
            
        c.drawString(margin, y_position, line)
        y_position -= (font_size + 2) # Line spacing
        
    c.save()
    return filepath
