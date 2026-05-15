from flask_jwt_extended import get_jwt_identity
from functools import wraps
from flask import jsonify


def role_required(*roles):
    """Decorator to require specific roles."""
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            current_user = get_jwt_identity()
            
            if not current_user:
                return jsonify({'error': 'Authentication required'}), 401
            
            if current_user.get('role') not in roles:
                return jsonify({'error': 'Insufficient permissions'}), 403
            
            return f(*args, **kwargs)
        return decorated_function
    return decorator