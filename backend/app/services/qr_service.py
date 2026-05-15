import qrcode
import os


def generate_qr_code(cert_id: str, base_url: str = "http://localhost:5000") -> str:
    """Generate a QR code for certificate verification."""
    
    verify_url = f"{base_url}/api/verify/{cert_id}"
    
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(verify_url)
    qr.make(fit=True)
    
    img = qr.make_image(fill_color="black", back_color="white")
    
    # Save QR code
    output_dir = os.path.join(os.path.dirname(__file__), '..', '..', 'certificates')
    os.makedirs(output_dir, exist_ok=True)
    
    output_path = os.path.join(output_dir, f"qr_{cert_id}.png")
    img.save(output_path)
    
    return output_path