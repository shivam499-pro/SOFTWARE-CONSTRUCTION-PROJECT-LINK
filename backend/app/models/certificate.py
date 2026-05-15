from .. import db
from datetime import datetime
import uuid


class Certificate(db.Model):
    __tablename__ = 'certificates'
    
    id = db.Column(db.Integer, primary_key=True)
    cert_id = db.Column(db.String(36), unique=True, default=lambda: str(uuid.uuid4()))
    recipient_name = db.Column(db.String(200), nullable=False)
    recipient_email = db.Column(db.String(120))
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    file_path = db.Column(db.String(500))
    status = db.Column(db.String(20), default='generated')  # generated, sent, failed
    issued_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    issuer_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    template_id = db.Column(db.Integer, db.ForeignKey('templates.id'), nullable=True)
    
    def __repr__(self):
        return f'<Certificate {self.cert_id} - {self.recipient_name}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'cert_id': self.cert_id,
            'recipient_name': self.recipient_name,
            'recipient_email': self.recipient_email,
            'title': self.title,
            'description': self.description,
            'file_path': self.file_path,
            'status': self.status,
            'issued_at': self.issued_at.isoformat()
        }