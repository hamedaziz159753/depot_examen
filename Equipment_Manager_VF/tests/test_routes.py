from app import db
from app.models import Equipment

def sample_equipment():
    return {
        "name": "Dell Latitude",
        "category": "Laptop",
        "serial_number": "SN-001",
        "location": "Lab A",
        "status": "Available",
    }

def test_home_page_is_available(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Parc informatique" in response.data

def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}

def test_add_equipment(client, app):
    response = client.post("/equipment/add", data=sample_equipment(), follow_redirects=True)
    assert response.status_code == 200
    assert "Dell Latitude" in response.get_data(as_text=True)
    with app.app_context():
        assert Equipment.query.count() == 1

def test_reject_duplicate_serial_number(client):
    client.post("/equipment/add", data=sample_equipment())
    duplicate = sample_equipment()
    duplicate["name"] = "Another laptop"
    response = client.post("/equipment/add", data=duplicate)
    assert response.status_code == 400
    assert "numéro de série existe déjà" in response.get_data(as_text=True)

def test_search_equipment(client):
    client.post("/equipment/add", data=sample_equipment())
    response = client.get("/?q=Dell")
    assert response.status_code == 200
    assert b"Dell Latitude" in response.data

def test_edit_equipment(client, app):
    client.post("/equipment/add", data=sample_equipment())
    with app.app_context():
        item_id = Equipment.query.first().id
    updated = sample_equipment()
    updated["name"] = "Dell Latitude Updated"
    response = client.post(f"/equipment/{item_id}/edit", data=updated, follow_redirects=True)
    assert response.status_code == 200
    assert b"Dell Latitude Updated" in response.data

def test_delete_equipment(client, app):
    client.post("/equipment/add", data=sample_equipment())
    with app.app_context():
        item_id = Equipment.query.first().id
    response = client.post(f"/equipment/{item_id}/delete", follow_redirects=True)
    assert response.status_code == 200
    with app.app_context():
        assert Equipment.query.count() == 0
