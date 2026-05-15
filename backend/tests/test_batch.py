import pytest
import json


def test_list_batch_jobs_empty(client, test_user):
    login_resp = client.post('/api/auth/login',
        json={'email': 'test@example.com', 'password': 'testpass123'},
        content_type='application/json')
    token = json.loads(login_resp.data)['access_token']
    
    response = client.get('/api/batch',
        headers={'Authorization': f'Bearer {token}'})
    assert response.status_code == 200