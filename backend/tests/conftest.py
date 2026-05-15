import pytest
from app import create_app, db
from app.models.user import User
import bcrypt


@pytest.fixture
def app():
    app = create_app('development')
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def test_user(app):
    password_hash = bcrypt.hashpw('testpass123'.encode('utf-8'), bcrypt.gensalt())
    user = User(email='test@example.com', password_hash=password_hash.decode('utf-8'), role='issuer')
    db.session.add(user)
    db.session.commit()
    return user