from celery import Celery
from flask import current_app
from .. import create_app, db
from ..services.batch_service import process_batch_file

celery = Celery(__name__, broker='redis://localhost:6379/0')


@celery.task
def process_batch_job(file_path: str, job_id: int):
    """Celery task to process batch certificate generation."""
    
    app = create_app()
    with app.app_context():
        process_batch_file(file_path, job_id)