import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication
from email.mime.text import MIMEText
from flask import current_app


def send_certificate_email(recipient_email: str, recipient_name: str, cert_path: str, cert_id: str):
    """Send certificate via email (optional feature)."""
    
    smtp_server = current_app.config.get('SMTP_SERVER')
    smtp_port = current_app.config.get('SMTP_PORT', 587)
    smtp_user = current_app.config.get('SMTP_USER')
    smtp_password = current_app.config.get('SMTP_PASSWORD')
    
    if not all([smtp_server, smtp_user, smtp_password]):
        return False
    
    try:
        msg = MIMEMultipart()
        msg['From'] = smtp_user
        msg['To'] = recipient_email
        msg['Subject'] = f"Your Certificate - {cert_id}"
        
        body = f"""
        Dear {recipient_name},
        
        Congratulations! Your certificate has been generated.
        
        Certificate ID: {cert_id}
        
        You can verify your certificate at: http://localhost:5000/api/verify/{cert_id}
        
        Best regards,
        Certificate Management System
        """
        
        msg.attach(MIMEText(body, 'plain'))
        
        with open(cert_path, 'rb') as f:
            attachment = MIMEApplication(f.read(), _subtype='pdf')
            attachment.add_header('Content-Disposition', 'attachment', filename=f'certificate_{cert_id}.pdf')
            msg.attach(attachment)
        
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()
        server.login(smtp_user, smtp_password)
        server.send_message(msg)
        server.quit()
        
        return True
    except Exception as e:
        print(f"Email send failed: {e}")
        return False