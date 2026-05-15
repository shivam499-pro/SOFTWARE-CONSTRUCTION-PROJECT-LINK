from flask import Blueprint, request, jsonify, send_file
from flask_jwt_extended import jwt_required, get_jwt_identity
from .. import db
from ..models.certificate import Certificate
from ..models.template import Template
from ..services.cert_generator import generate_certificate
from ..services.qr_service import generate_qr_code
from ..services.storage_service import upload_to_storage
import os

certificates_bp = Blueprint('certificates', __name__)


@certificates_bp.route('', methods=['POST'])
@jwt_required()
def issue_certificate():
    current_user = get_jwt_identity()
    data = request.get_json()
    
    if not data or not data.get('recipient_name') or not data.get('title'):
        return jsonify({'error': 'Recipient name and title required'}), 400
    
    template = None
    if data.get('template_id'):
        template = Template.query.get(data['template_id'])
        if not template:
            return jsonify({'error': 'Template not found'}), 404
    
    cert = Certificate(
        recipient_name=data['recipient_name'],
        recipient_email=data.get('recipient_email'),
        title=data['title'],
        description=data.get('description'),
        issuer_id=current_user['id'],
        template_id=template.id if template else None
    )
    
    db.session.add(cert)
    db.session.commit()
    
    # Generate certificate PDF
    try:
        cert_path = generate_certificate(cert, template)
        cert.file_path = cert_path
        
        # Upload to storage
        storage_url = upload_to_storage(cert_path, f"{cert.cert_id}.pdf")
        cert.file_path = storage_url
        
        db.session.commit()
        
        return jsonify(cert.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@certificates_bp.route('', methods=['GET'])
@jwt_required()
def list_certificates():
    current_user = get_jwt_identity()
    
    certs = Certificate.query.filter_by(issuer_id=current_user['id']).all()
    return jsonify([cert.to_dict() for cert in certs]), 200


@certificates_bp.route('/<cert_id>', methods=['GET'])
@jwt_required()
def get_certificate(cert_id):
    current_user = get_jwt_identity()
    
    cert = Certificate.query.filter_by(cert_id=cert_id, issuer_id=current_user['id']).first()
    
    if not cert:
        return jsonify({'error': 'Certificate not found'}), 404
    
    return jsonify(cert.to_dict()), 200


@certificates_bp.route('/<cert_id>/download', methods=['GET'])
@jwt_required()
def download_certificate(cert_id):
    current_user = get_jwt_identity()
    
    cert = Certificate.query.filter_by(cert_id=cert_id, issuer_id=current_user['id']).first()
    
    if not cert:
        return jsonify({'error': 'Certificate not found'}), 404
    
    if cert.file_path and cert.file_path.startswith('http'):
        # Return URL for cloud storage
        return jsonify({'download_url': cert.file_path}), 200
    
    if cert.file_path and os.path.exists(cert.file_path):
        return send_file(cert.file_path, as_attachment=True, download_name=f"certificate_{cert_id}.pdf")
    
    return jsonify({'error': 'Certificate file not found'}), 404


@certificates_bp.route('/<cert_id>', methods=['DELETE'])
@jwt_required()
def delete_certificate(cert_id):
    current_user = get_jwt_identity()
    
    cert = Certificate.query.filter_by(cert_id=cert_id, issuer_id=current_user['id']).first()
    
    if not cert:
        return jsonify({'error': 'Certificate not found'}), 404
    
    db.session.delete(cert)
    db.session.commit()
    
    return jsonify({'message': 'Certificate deleted'}), 200