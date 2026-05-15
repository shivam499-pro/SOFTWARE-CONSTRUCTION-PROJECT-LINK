from flask import Blueprint, jsonify
from ..models.certificate import Certificate

verify_bp = Blueprint('verify', __name__)


@verify_bp.route('/<cert_id>', methods=['GET'])
def verify_certificate(cert_id):
    cert = Certificate.query.filter_by(cert_id=cert_id).first()
    
    if not cert:
        return jsonify({
            'valid': False,
            'error': 'Certificate not found'
        }), 404
    
    return jsonify({
        'valid': True,
        'certificate': {
            'cert_id': cert.cert_id,
            'recipient_name': cert.recipient_name,
            'title': cert.title,
            'issued_at': cert.issued_at.isoformat()
        }
    }), 200