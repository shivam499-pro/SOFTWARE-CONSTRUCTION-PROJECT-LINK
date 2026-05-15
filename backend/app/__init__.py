from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_jwt_extended import JWTManager
from flask_cors import CORS
from .config import config_by_name

db = SQLAlchemy()
migrate = Migrate()
jwt = JWTManager()


def create_app(config_name='development'):
    app = Flask(__name__)
    app.config.from_object(config_by_name[config_name])
    
    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    CORS(app)
    
    # Register blueprints
    from .routes.auth import auth_bp
    from .routes.certificates import certificates_bp
    from .routes.batch import batch_bp
    from .routes.templates import templates_bp
    from .routes.verify import verify_bp
    
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(certificates_bp, url_prefix='/api/certs')
    app.register_blueprint(batch_bp, url_prefix='/api/batch')
    app.register_blueprint(templates_bp, url_prefix='/api/templates')
    app.register_blueprint(verify_bp, url_prefix='/api/verify')
    
    return app