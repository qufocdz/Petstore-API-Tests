from datetime import datetime
import pytest
import requests

STORE_URL = "https://petstore.swagger.io/v2/store"

# TC16: Placing an order for pet
def test_place_pet_order(existing_pet):
    order_data = {
        "id": 123456789,
        "petId": existing_pet["id"],
        "quantity": 1,
        "shipDate": datetime.utcnow().isoformat() + "Z",
        "status": "placed",
        "complete": True
    }

    res = requests.post(STORE_URL+"/order", json=order_data)
    assert res.status_code == 200, f"Order placement failed. Status code: {res.status_code}"

    assert int(res.json()["id"]) == order_data["id"], f"Created order with wrong ID: {res.json()['message']}"

    requests.delete(STORE_URL+"/order/"+str(order_data["id"]))

# TC16NF: Placing an order for nonexistent pet
def test_place_pet_order_nonexistent(nonexistent_pet):
    order_data = {
        "id": 123456789,
        "petId": nonexistent_pet["id"],
        "quantity": 1,
        "shipDate": datetime.utcnow().isoformat() + "Z",
        "status": "placed",
        "complete": True
    }

    res = requests.post(STORE_URL+"/order", json=order_data)
    assert res.status_code == 404, f"Nonexistent pet did not raise 404 error. Instead response code is: {res.status_code}"

    requests.delete(STORE_URL + "/order/" + str(order_data["id"]))

# TC16N: Placing an invalid order
def test_place_pet_order_invalid():
    invalid_order_data = {
        "id": 0
    }

    res = requests.post(STORE_URL+"/order", json=invalid_order_data)
    assert res.status_code == 400, f"Invalid order did not raise 400 error. Instead response code is: {res.status_code}"

    requests.delete(STORE_URL + "/order/" + str(invalid_order_data["id"]))


# TC17: Returning pet inventories by status
def test_get_pet_inventory_by_status():
    res = requests.get(STORE_URL + "/inventory")
    assert res.status_code == 200, f"Finding pet inventories by status failed. Status code: {res.status_code}"

    assert res.json() is not None, f"Pet inventory was not returned."

# TC17N: Returning pet inventories by status using wrong method
def test_get_pet_inventory_by_status_wrong_method():
    res = requests.put(STORE_URL + "/inventory")
    assert res.status_code == 405, f"Unexpected status code: {res.status_code}"


# TC18: Finding purchase by order ID
def test_get_purchase_by_order_id(existing_order):
    res = requests.get(STORE_URL + "/order/" + str(existing_order["id"]))
    assert res.status_code == 200, f"Finding purchase by order ID failed. Status code: {res.status_code}"

    assert int(res.json()["id"]) == existing_order["id"], f"Created order with wrong ID: {res.json()['message']}"

# TC18NF: Finding purchase by nonexistent order ID
def test_get_purchase_by_order_id_nonexistent(nonexistent_order):
    res = requests.get(STORE_URL + "/order/" + str(nonexistent_order["id"]))
    assert res.status_code == 404, f"Nonexistent order ID did not raise 404 error. Instead response code is: {res.status_code}"

# TC18N: Finding purchase by invalid order ID
def test_get_purchase_by_order_id_invalid():
    res = requests.get(STORE_URL + "/order/" + str(0.31415))
    assert res.status_code == 400, f"Invalid order ID did not raise 400 error. Instead response code is: {res.status_code}"

# TC19: Deleting an existing order
def test_delete_order(existing_order):
    res = requests.delete(STORE_URL+"/order/"+str(existing_order["id"]))
    assert res.status_code == 200, f"Deletion of existing order was unsuccessful. Instead response is code: {res.status_code}"

    assert int(res.json()["message"]) == existing_order["id"], f"Deleted order with wrong ID: {res.json()['message']}"

# TC19NF: Deleting an nonexistent order
def test_delete_order_nonexistent(nonexistent_order):
    res = requests.delete(STORE_URL+"/"+str(nonexistent_order["id"]))
    assert res.status_code == 404, f"Nonexistent order did not raise 404 error. Instead response code is: {res.status_code}"

# TC19N: Deleting an invalid order
def test_delete_order_invalid(invalid_pet):
    res = requests.delete(STORE_URL+"/"+str(0.31415))
    assert res.status_code == 400, f"Invalid order did not raise 400 error. Instead response is code: {res.status_code}"