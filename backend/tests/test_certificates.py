import pytest
import json


def test_list_certificates_empty(client, test_user):
    # Login first
    login_resp = client.post('/api/auth/login',
        json={'email': 'test@example.com', 'password': 'testpass123'},
        content_type='application/json')
    token = json.loads(login_resp.data)['access_token']
    
    response = client.get('/api/certs',
        headers={'Authorization': f'Bearer {token}'})
    assert response.status_code == 200


def test_issue_certificate(client, test_user):
    login_resp = client.post('/api/auth/login',
        json={'email': 'test@example.com', 'password': 'testpass123'},
        content_type='application/json')
    token = json.loads(login_resp.data)['access_token']
    
    response = client.post('/api/certs',
        json={
            'recipient_name': 'John Doe',
            'title': 'Certificate of Completion'
        },
        headers={'Authorization': f'Bearer {token}'},
        content_type='application/json')
    assert response.status_code == 201