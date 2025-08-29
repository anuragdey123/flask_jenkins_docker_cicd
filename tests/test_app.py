import pytest
import requests
import time

BASE_URL = 'http://localhost:5000'

def test_hello_endpoint():
    response = requests.get(f"{BASE_URL}/")
    assert response.status_code == 200
    data = response.json()
    assert 'message' in data
    assert data['status'] == 'success'

def test_health_endpoint():
    response = requests.get(f"{BASE_URL}/health")
    assert response.status_code == 200
    assert response.json() == {'status': 'healthy'}

if __name__ == '__main__':
    # Wait for the app to start
    time.sleep(2)
    pytest.main(['-v', __file__])
