import pytest
from app import create_app, db


@pytest.fixture
def client():
    app = create_app("sqlite:///:memory:")
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client
    with app.app_context():
        db.drop_all()


def test_index_page_loads(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Student Management System" in response.data


def test_add_student(client):
    response = client.post(
        "/add",
        data={"name": "Ali", "email": "ali@test.com", "course": "DevOps"},
        follow_redirects=True,
    )
    assert response.status_code == 200
    assert b"Ali" in response.data
    assert b"DevOps" in response.data


def test_update_student(client):
    client.post("/add", data={"name": "Ali", "email": "ali@test.com", "course": "DevOps"})
    response = client.post(
        "/edit/1",
        data={"name": "Ahmed", "email": "ahmed@test.com", "course": "Cloud"},
        follow_redirects=True,
    )
    assert b"Ahmed" in response.data
    assert b"ali@test.com" not in response.data


def test_delete_student(client):
    client.post("/add", data={"name": "Ali", "email": "ali@test.com", "course": "DevOps"})
    response = client.post("/delete/1", follow_redirects=True)
    assert response.status_code == 200
    assert b"ali@test.com" not in response.data
