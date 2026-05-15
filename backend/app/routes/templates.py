from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from .. import db
from ..models.template import Template
from werkzeug.utils import secure_filename
import os

templates_bp = Blueprint('templates', __name__)

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'pdf'}


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@templates_bp.route('', methods=['GET'])
@jwt_required()
def list_templates():
    current_user = get_jwt_identity()
    
    templates = Template.query.filter_by(creator_id=current_user['id']).all()
    return jsonify([t.to_dict() for t in templates]), 200


@templates_bp.route('', methods=['POST'])
@jwt_required()
def create_template():
    current_user = get_jwt_identity()
    
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'error': 'Invalid file type. Use PNG, JPG, or PDF'}), 400
    
    filename = secure_filename(file.filename)
    
    # Save template
    upload_dir = os.path.join(os.path.dirname(__file__), '..', '..', 'templates_store')
    os.makedirs(upload_dir, exist_ok=True)
    file_path = os.path.join(upload_dir, filename)
    file.save(file_path)
    
    template = Template(
        name=request.form.get('name', filename),
        description=request.form.get('description', ''),
        file_path=file_path,
        creator_id=current_user['id']
    )
    
    db.session.add(template)
    db.session.commit()
    
    return jsonify(template.to_dict()), 201


@templates_bp.route('/<int:template_id>', methods=['GET'])
@jwt_required()
def get_template(template_id):
    current_user = get_jwt_identity()
    
    template = Template.query.filter_by(id=template_id, creator_id=current_user['id']).first()
    
    if not template:
        return jsonify({'error': 'Template not found'}), 404
    
    return jsonify(template.to_dict()), 200


@templates_bp.route('/<int:template_id>', methods=['DELETE'])
@jwt_required()
def delete_template(template_id):
    current_user = get_jwt_identity()
    
    template = Template.query.filter_by(id=template_id, creator_id=current_user['id']).first()
    
    if not template:
        return jsonify({'error': 'Template not found'}), 404
    
    db.session.delete(template)
    db.session.commit()
    
    return jsonify({'message': 'Template deleted'}), 200