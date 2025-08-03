import pytest
import requests
from datetime import datetime

BASE_URL = "https://petstore.swagger.io/v2"
USER_URL = BASE_URL + "/user"
PET_URL = BASE_URL + "/pet"
STORE_URL = BASE_URL + "/store"

@pytest.fixture
def existing_user():
    user_data = {
        "id": 135352035,
        "username": "exuser",
        "firstName": "User",
        "lastName": "Existing",
        "email": "user@gmail.com",
        "password": "qwerty",
        "phone": "123456789",
        "userStatus": 1
    }
    # Creating the user
    res = requests.post(USER_URL, json=user_data)
    assert res.status_code == 200, f"Creating user failed with code: {res.status_code}"
    yield user_data

    # Deleting user after test
    requests.delete(f"{USER_URL}/{user_data['username']}")

@pytest.fixture
def nonexistent_user():
    user_data = {
        "id": 1,
        "username": "forsurethereisnouserwiththisusername89067986968",
        "firstName": "User",
        "lastName": "NonExisting",
        "email": "nonexistentuser@gmail.com",
        "password": "asdf",
        "phone": "987654321",
        "userStatus": 1
    }
    requests.delete(f"{USER_URL}/{user_data['username']}")
    yield user_data

@pytest.fixture
def invalid_user():
    user_data = {
        "id": 2,
        "username": "\n*!   @<3", # This username contains illegal characters making the user invalid.
        "firstName": "User",
        "lastName": "Invalid",
        "email": "invaliduser@gmail.com",
        "password": "gg",
        "phone": "000000000",
        "userStatus": 1
    }
    yield user_data

@pytest.fixture
def existing_pet():
    pet_data = {
            "id": 5123215476,
            "category": {
              "id": 2,
              "name": "Cats"
            },
            "name": "Pela",
            "photoUrls": [
                "https://example.com/photos/pela.jpg"
            ],
            "tags": [
            {
                "id": 13,
                "name": "mean"
            },
            {
                "id": 16,
                "name": "lazy"
            }
            ],
            "status": "available"
        }
    # Creating pet
    res = requests.post(PET_URL, json=pet_data)
    assert res.status_code == 200, f"Creating pet failed with code: {res.status_code}"
    yield pet_data

    # Deleting pet after test
    requests.delete(f"{PET_URL}/{pet_data['id']}", headers={"api_key":"special-key"})

@pytest.fixture
def nonexistent_pet():
    pet_data = {
        "id": 9972376286,
        "category": {
            "id": 2,
            "name": "Cats"
        },
        "name": "Prowler",
        "photoUrls": [
            "https://example.com/photos/pela.jpg"
        ],
        "tags": [
            {
                "id": 13,
                "name": "mean"
            },
            {
                "id": 16,
                "name": "lazy"
            }
        ],
        "status": "available"
    }
    requests.delete(f"{PET_URL}/{pet_data['id']}", headers={"api_key":"special-key"})
    yield pet_data

@pytest.fixture
def invalid_pet():
    pet_data = {
        "id": 1.25, # Float number ID should be invalid
        "category": {
            "id": 2,
            "name": "Beaver"
        },
        "name": "Bro",
        "photoUrls": [
            "https://example.com/photos/bbro.jpg"
        ],
        "tags": [
            {
                "id": 18,
                "name": "strong"
            },
            {
                "id": 20,
                "name": "slippery"
            }
        ],
        "status": "pending"
    }
    yield pet_data


@pytest.fixture
def existing_order(existing_pet):
    order_data = {
        "id": 10,
        "petId": existing_pet["id"],
        "quantity": 1,
        "shipDate": datetime.utcnow().isoformat() + "Z",
        "status": "placed",
        "complete": True
    }
    # Creating the order
    res = requests.post(STORE_URL+"/order/", json=order_data)
    assert res.status_code == 200, f"Creating order failed with code: {res.status_code}"
    yield order_data

    # Deleting order after test
    requests.delete(f"{STORE_URL}/order/{order_data['id']}")

@pytest.fixture
def nonexistent_order(nonexistent_pet):
    order_data = {
        "id": 789789723234234,
        "petId": nonexistent_pet["id"],
        "quantity": 1,
        "shipDate": datetime.utcnow().isoformat() + "Z",
        "status": "placed",
        "complete": True
    }
    yield order_data