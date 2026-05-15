import pytest
import json


def test_verify_nonexistent_certificate(client):
    response = client.get('/api/verify/nonexistent-id')
    assert response.status_code == 404