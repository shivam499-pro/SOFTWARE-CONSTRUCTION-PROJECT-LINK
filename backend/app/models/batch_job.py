from .. import db
from datetime import datetime
import uuid


class BatchJob(db.Model):
    __tablename__ = 'batch_jobs'
    
    id = db.Column(db.Integer, primary_key=True)
    job_id = db.Column(db.String(36), unique=True, default=lambda: str(uuid.uuid4()))
    file_name = db.Column(db.String(255), nullable=False)
    total_records = db.Column(db.Integer, default=0)
    processed_records = db.Column(db.Integer, default=0)
    status = db.Column(db.String(20), default='pending')  # pending, processing, completed, failed
    error_message = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    completed_at = db.Column(db.DateTime)
    
    issuer_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    def __repr__(self):
        return f'<BatchJob {self.job_id} - {self.status}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'job_id': self.job_id,
            'file_name': self.file_name,
            'total_records': self.total_records,
            'processed_records': self.processed_records,
            'status': self.status,
            'error_message': self.error_message,
            'created_at': self.created_at.isoformat(),
            'completed_at': self.completed_at.isoformat() if self.completed_at else None
        }
    
    @property
    def progress(self):
        if self.total_records == 0:
            return 0
        return int((self.processed_records / self.total_records) * 100)