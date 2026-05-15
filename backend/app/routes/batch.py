from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from .. import db
from ..models.batch_job import BatchJob
from ..services.batch_service import process_batch_file
from werkzeug.utils import secure_filename
import os

batch_bp = Blueprint('batch', __name__)

ALLOWED_EXTENSIONS = {'csv', 'xlsx', 'xls'}


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@batch_bp.route('/upload', methods=['POST'])
@jwt_required()
def upload_batch():
    current_user = get_jwt_identity()
    
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'error': 'Invalid file type. Use CSV or Excel'}), 400
    
    filename = secure_filename(file.filename)
    
    # Save file temporarily
    upload_dir = os.path.join(os.path.dirname(__file__), '..', '..', 'certificates')
    os.makedirs(upload_dir, exist_ok=True)
    file_path = os.path.join(upload_dir, filename)
    file.save(file_path)
    
    # Create batch job
    batch_job = BatchJob(
        file_name=filename,
        issuer_id=current_user['id']
    )
    
    db.session.add(batch_job)
    db.session.commit()
    
    # Process batch asynchronously
    process_batch_file(file_path, batch_job.id)
    
    return jsonify(batch_job.to_dict()), 201


@batch_bp.route('/<job_id>', methods=['GET'])
@jwt_required()
def get_batch_status(job_id):
    current_user = get_jwt_identity()
    
    batch_job = BatchJob.query.filter_by(job_id=job_id, issuer_id=current_user['id']).first()
    
    if not batch_job:
        return jsonify({'error': 'Batch job not found'}), 404
    
    return jsonify(batch_job.to_dict()), 200


@batch_bp.route('', methods=['GET'])
@jwt_required()
def list_batch_jobs():
    current_user = get_jwt_identity()
    
    jobs = BatchJob.query.filter_by(issuer_id=current_user['id']).order_by(BatchJob.created_at.desc()).all()
    
    return jsonify([job.to_dict() for job in jobs]), 200