import pytest
import json


def test_register(client):
    response = client.post('/api/auth/register', 
        json={'email': 'newuser@example.com', 'password': 'password123'},
        content_type='application/json')
    assert response.status_code == 201


def test_login(client, test_user):
    response = client.post('/api/auth/login',
        json={'email': 'test@example.com', 'password': 'testpass123'},
        content_type='application/json')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert 'access_token' in data


def test_login_invalid(client):
    response = client.post('/api/auth/login',
        json={'email': 'test@example.com', 'password': 'wrongpassword'},
        content_type='application/json')
    assert response.status_code == 401