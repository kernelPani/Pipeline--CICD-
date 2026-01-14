import pytest
import sys
import os

# Agregamos src al path para poder importar app
sys.path.append(os.path.join(os.path.dirname(__file__), '../src'))

from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_homepage(client):
    """Testea que la pagina de inicio cargue correctamente"""
    response = client.get('/')
    assert response.status_code == 200
    assert b"CI/CD" in response.data

def test_status(client):
    """Testea el endpoint de estado"""
    response = client.get('/status')
    assert response.status_code == 200
    assert response.json['status'] == 'ok'
