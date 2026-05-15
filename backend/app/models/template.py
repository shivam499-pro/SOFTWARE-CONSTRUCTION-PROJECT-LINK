from .. import db
from datetime import datetime


class Template(db.Model):
    __tablename__ = 'templates'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    file_path = db.Column(db.String(500), nullable=False)
    is_default = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    creator_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    certificates = db.relationship('Certificate', backref='template', lazy=True)
    
    def __repr__(self):
        return f'<Template {self.name}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'file_path': self.file_path,
            'is_default': self.is_default,
            'created_at': self.created_at.isoformat()
        }