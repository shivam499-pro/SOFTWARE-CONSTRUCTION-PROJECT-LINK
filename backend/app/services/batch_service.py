import pandas as pd
from .. import db
from ..models.batch_job import BatchJob
from ..models.certificate import Certificate
from ..services.cert_generator import generate_certificate
from ..services.storage_service import upload_to_storage
import os


def process_batch_file(file_path: str, job_id: int):
    """Process a batch file and generate certificates."""
    
    job = BatchJob.query.get(job_id)
    if not job:
        return
    
    try:
        # Read file
        if file_path.endswith('.csv'):
            df = pd.read_csv(file_path)
        else:
            df = pd.read_excel(file_path)
        
        job.total_records = len(df)
        job.status = 'processing'
        db.session.commit()
        
        # Process each row
        for index, row in df.iterrows():
            try:
                cert = Certificate(
                    recipient_name=row.get('recipient_name', row.get('name', '')),
                    recipient_email=row.get('recipient_email', row.get('email', '')),
                    title=row.get('title', 'Certificate'),
                    description=row.get('description', ''),
                    issuer_id=job.issuer_id
                )
                
                db.session.add(cert)
                db.session.commit()
                
                # Generate certificate
                cert_path = generate_certificate(cert)
                storage_url = upload_to_storage(cert_path, f"{cert.cert_id}.pdf")
                cert.file_path = storage_url
                
                job.processed_records += 1
                db.session.commit()
                
            except Exception as e:
                print(f"Error processing row {index}: {e}")
                continue
        
        job.status = 'completed'
        from datetime import datetime
        job.completed_at = datetime.utcnow()
        db.session.commit()
        
    except Exception as e:
        job.status = 'failed'
        job.error_message = str(e)
        db.session.commit()
    
    finally:
        # Clean up file
        if os.path.exists(file_path):
            os.remove(file_path)