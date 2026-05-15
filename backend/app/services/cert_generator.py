import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from ..models.certificate import Certificate
from ..models.template import Template


def generate_certificate(cert: Certificate, template: Template = None) -> str:
    """Generate a PDF certificate using ReportLab."""
    
    # Create output directory if needed
    output_dir = os.path.join(os.path.dirname(__file__), '..', '..', 'certificates')
    os.makedirs(output_dir, exist_ok=True)
    
    output_path = os.path.join(output_dir, f"{cert.cert_id}.pdf")
    
    # Create PDF
    c = canvas.Canvas(output_path, pagesize=letter)
    width, height = letter
    
    # If template exists, use it as background
    if template and os.path.exists(template.file_path):
        try:
            img = ImageReader(template.file_path)
            c.drawImage(img, 0, 0, width=width, height=height)
        except Exception:
            pass  # Fall back to blank background
    
    # Add certificate content
    c.setFont("Helvetica-Bold", 24)
    c.drawCentredString(width / 2, height - 150, cert.title)
    
    c.setFont("Helvetica", 16)
    c.drawCentredString(width / 2, height - 250, f"This is to certify that")
    
    c.setFont("Helvetica-Bold", 20)
    c.drawCentredString(width / 2, height - 300, cert.recipient_name)
    
    if cert.description:
        c.setFont("Helvetica", 12)
        text_obj = c.beginText(width / 2 - 200, height - 350)
        text_obj.textLines(cert.description)
        c.drawText(text_obj)
    
    # Add issue date
    c.setFont("Helvetica", 10)
    c.drawString(100, 100, f"Issued on: {cert.issued_at.strftime('%B %d, %Y')}")
    
    # Add certificate ID
    c.drawString(100, 80, f"Certificate ID: {cert.cert_id}")
    
    c.save()
    
    return output_path