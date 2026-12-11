import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base, get_db
from app.main import app

engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
TestingSession = sessionmaker(bind=engine, autocommit=False, autoflush=False)

SAMPLE = {'astronaut_name': 'Shubhanshu Shukla', 'astronaut_rank': 'Group Captain', 'mission_name': 'Gaganyaan-1', 'spacecraft': 'Gaganyaan Orbital Module', 'launch_date': '2027-03-01', 'mission_duration_days': 7, 'mission_status': 'Planned'}
URL = "/missions"


def override_get_db():
    db = TestingSession()
    try:
        yield db
    finally:
        db.close()


@pytest.fixture()
def client():
    Base.metadata.create_all(bind=engine)
    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=engine)


def make(client, **overrides):
    r = client.post(URL, json={**SAMPLE, **overrides})
    assert r.status_code == 201, r.text
    return r.json()


def test_create_and_get(client):
    created = make(client)
    assert created["id"] == 1
    r = client.get(f"{URL}/{created['id']}")
    assert r.status_code == 200
    for k, v in SAMPLE.items():
        assert r.json()[k] == v


def test_list(client):
    make(client)
    make(client)
    r = client.get(URL)
    assert r.status_code == 200 and len(r.json()) == 2


def test_update(client):
    created = make(client)
    r = client.put(f"{URL}/{created['id']}", json={"mission_status": 'Completed'})
    assert r.status_code == 200
    assert r.json()["mission_status"] == 'Completed'


def test_empty_update_rejected(client):
    created = make(client)
    assert client.put(f"{URL}/{created['id']}", json={}).status_code == 400


def test_delete(client):
    created = make(client)
    assert client.delete(f"{URL}/{created['id']}").status_code == 200
    assert client.get(f"{URL}/{created['id']}").status_code == 404


@pytest.mark.parametrize("method", ["get", "put", "delete"])
def test_404_for_missing(client, method):
    kwargs = {"json": {"mission_status": 'Active'}} if method == "put" else {}
    r = getattr(client, method)(f"{URL}/999", **kwargs)
    assert r.status_code == 404
    assert "not found" in r.json()["detail"]


@pytest.mark.parametrize("field,value", [('mission_duration_days', 0), ('mission_duration_days', -5), ('mission_status', 'Aborted')])
def test_validation_on_create(client, field, value):
    r = client.post(URL, json={**SAMPLE, field: value})
    assert r.status_code == 422


@pytest.mark.parametrize("field,value", [('mission_duration_days', 0), ('mission_duration_days', -5), ('mission_status', 'Aborted')])
def test_validation_on_update(client, field, value):
    created = make(client)
    r = client.put(f"{URL}/{created['id']}", json={field: value})
    assert r.status_code == 422


def test_get_active_missions(client):
    make(client, mission_status='Active')
    make(client, mission_status='Completed')
    make(client, mission_status='Active')
    r = client.get(URL + "/active")
    assert r.status_code == 200
    data = r.json()
    assert len(data) == 2
    assert all(item["mission_status"] == 'Active' for item in data)
