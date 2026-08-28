import pytest
from app import create_app, db

@pytest.fixture()
def client():
 app=create_app(True, 'sqlite:///:memory:')
 with app.app_context():
  db.drop_all(); db.create_all()
 with app.test_client() as c: yield c
 with app.app_context(): db.session.remove(); db.drop_all()

def test_health(client):
 r=client.get('/health'); assert r.status_code==200 and r.json['status']=='ok'


def test_root(client):
 r=client.get('/'); assert r.status_code==200
