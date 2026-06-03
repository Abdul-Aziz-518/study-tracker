import pytest
from app import creating_app, db

@pytest.fixture
def app(tmp_path):
    db_path = tmp_path / "test.db"
    app = creating_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": f"sqlite:///{db_path}",
        "SQLALCHEMY_TRACK_MODIFICATIONS": False,
        "SECRET_KEY": "test",
    })
    with app.app_context():
        db.create_all()
    yield app

@pytest.fixture
def client(app):
    return app.test_client()


def test_home_shows_empty_state(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "You haven’t added any study topics yet." in response.get_data(as_text=True)


def test_add_topic(client):
    response = client.post("/add", data={"topic": "Math", "description": "Algebra"}, follow_redirects=True)
    text = response.get_data(as_text=True)
    assert response.status_code == 200
    assert "Topic added successfully." in text
    assert "Math" in text


def test_edit_topic(client):
    client.post("/add", data={"topic": "Science", "description": "Physics"}, follow_redirects=True)
    response = client.post("/topic/1/edit", data={"topic": "Science Updated", "description": "Physics review"}, follow_redirects=True)
    text = response.get_data(as_text=True)
    assert "Topic updated successfully." in text
    assert "Science Updated" in text


def test_delete_topic(client):
    client.post("/add", data={"topic": "History"}, follow_redirects=True)
    response = client.post("/topic/1/delete", follow_redirects=True)
    assert "Topic removed." in response.get_data(as_text=True)
