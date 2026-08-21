from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_homepage_renders_skill_patashala():
    response = client.get('/')
    assert response.status_code == 200
    assert 'Skill Patashala' in response.text
    assert 'AI for Data Analysis Mastery' in response.text


def test_courses_api_returns_courses():
    response = client.get('/api/courses')
    assert response.status_code == 200
    data = response.json()
    assert len(data['courses']) >= 6
    assert data['courses'][0]['slug'] == 'ai-data-analysis'


def test_lead_creation():
    response = client.post('/api/leads', json={'name': 'Asha', 'email': 'asha@example.com', 'interest': 'Power BI'})
    assert response.status_code == 201
    assert response.json()['lead']['interest'] == 'Power BI'
