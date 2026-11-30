import requests
 
 
BASE_URL = "https://reqres.in/api"
 
 
def test_get_user():
 
    response = requests.get(
        f"{BASE_URL}/users/2"
    )
 
    assert response.status_code == 200
 
    body = response.json()
 
    assert body["data"]["id"] == 2
 
 
def test_create_user():
 
    payload = {
        "name": "Arianny",
        "job": "QA Automation"
    }
 
    response = requests.post(
        f"{BASE_URL}/users",
        json=payload
    )
 
    assert response.status_code == 201
 
 
def test_delete_user():
 
    response = requests.delete(
        f"{BASE_URL}/users/2"
    )
 
    assert response.status_code == 204