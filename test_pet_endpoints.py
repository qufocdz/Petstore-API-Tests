import time

import pytest
import requests

from conftest import nonexistent_pet

BASE_URL = "https://petstore.swagger.io/v2"
PET_URL = BASE_URL + "/pet"

raw_pet_data = {
  "id": 876876954,
  "category": {
    "id": 1,
    "name": "Dogs"
  },
  "name": "Racuch",
  "photoUrls": [
    "https://example.com/photos/bolt.jpg"
  ],
  "tags": [
    {
      "id": 10,
      "name": "friendly"
    },
    {
      "id": 11,
      "name": "trained"
    }
  ],
  "status": "available"
}

# TC9: Creating pet using correct data
def test_create_pet():
    res = requests.post(PET_URL, json=raw_pet_data)
    assert res.status_code == 200, f"Pet creation failed with code: {res.status_code}"

    assert int(res.json()["id"]) == raw_pet_data["id"], f"Pet created with wrong ID: {res.json()['message']}"

    requests.delete(PET_URL+"/"+str(raw_pet_data["id"]))

# TC9N: Creating pet using invalid input
def test_create_pet_invalid():
    invalid_pet_data = {"invalid":"data"}

    res = requests.post(PET_URL, json=invalid_pet_data)
    assert res.status_code == 405, f"Error was not raised despite receiving invalid input. Response code: {res.status_code}"


# TC10: Uploading pet image
def test_upload_pet_image(existing_pet):
    metadata = "Some important metadata."
    files = {
        "file": ("cat.jpg", open("assets/cat.jpg", "rb"), "image/jpeg")
    }
    data = {
        "additionalMetadata": metadata
    }

    res = requests.post(PET_URL+"/"+str(existing_pet["id"])+"/uploadImage", data=data, files=files)
    assert res.status_code == 200, f"Unable to upload pet image. Response code: {res.status_code}"

    assert res.json()["message"] is not None, f"Missing upload info."

# TC10NF: Uploading nonexistent pet image
def test_upload_pet_image_nonexistent(nonexistent_pet):
    metadata = "Some important metadata."
    files = {
        "file": ("cat.jpg", open("assets/cat.jpg", "rb"), "image/jpeg")
    }
    data = {
        "additionalMetadata": metadata
    }

    res = requests.post(PET_URL+"/"+str(nonexistent_pet["id"])+"/uploadImage", data=data, files=files)
    assert res.status_code == 404, f"Nonexistent pet did not raise 404 error. Instead response code is: {res.status_code}"

# TC10N: Uploading pet image with no file
def test_upload_pet_image_no_file(existing_pet):
    metadata = "Some important metadata."
    data = {
        "additionalMetadata": metadata
    }

    res = requests.post(PET_URL+"/"+str(existing_pet["id"])+"/uploadImage", data=data)
    assert res.status_code != 200, f"Sending request without file did not raise error. Instead response code is: {res.status_code}"


# TC11: Updating pet's name and status with form
def test_update_pet_with_form(existing_pet):
    data = {
        "name": "Bubu",
        "status": "unavailable"
    }
    time.sleep(1)
    res = requests.post(PET_URL+"/"+str(existing_pet["id"]), data=data)
    assert res.status_code == 200, f"Updating pet with form was unsuccesful. Response code: {res.status_code}"

    assert int(res.json()["message"]) == existing_pet["id"], f"Pet updated with wrong ID: {res.json()['message']}"

# TC11NF: Updating nonexistent pet's name and status with form
def test_update_pet_with_form_nonexistent(nonexistent_pet):
    data = {
        "name": "Bubu",
        "status": "unavailable"
    }

    res = requests.post(PET_URL+"/"+str(nonexistent_pet["id"]), data=data)
    assert res.status_code == 404, f"Nonexistent pet did not raise 404 error. Instead response code is: {res.status_code}"

# TC11N: Updating pet's name and status with invalid form
def test_update_pet_with_form_invalid(existing_pet):
    data = {
        "wrong" : "data"
    }

    res = requests.post(PET_URL+"/"+str(existing_pet["id"]), data=data)
    assert res.status_code == 405, f"Sending request with broken form did not raise 405 error. Instead response code is: {res.status_code}"


# TC12: Getting pet by ID
def test_get_pet(existing_pet):
    res = requests.get(PET_URL+"/"+str(existing_pet["id"]))
    time.sleep(1)
    assert res.status_code == 200, f"Existing pet not found. Instead response code is {res.status_code}"

    assert int(res.json()["id"]) == existing_pet["id"], f"Got pet with wrong ID: {res.json()['message']}"

# TC12NF: Getting nonexistent pet by ID
def test_get_pet_nonexistent(nonexistent_pet):
    res = requests.get(PET_URL+"/"+str(nonexistent_pet["id"]))
    assert res.status_code == 404, f"Nonexistent pet did not raise 404 error. Instead response code is: {res.status_code}"

# TC12N: Getting pet by invalid ID
def test_get_pet_invalid():
    invalid_id = ""
    res = requests.get(PET_URL+"/"+invalid_id)
    assert res.status_code == 400, f"Invalid pet ID did not raise 400 error. Instead response code is: {res.status_code}"


# TC13: Finding pets by status
def test_get_pets_by_status():
    searched_status = "available"

    res = requests.get(PET_URL+"/findByStatus", params={"status":searched_status})
    assert res.status_code == 200, f"Finding pets by status was unsuccessful. Response code: {res.status_code}"

# TC13N: Finding pets using invalid status
def test_get_pets_by_status_invalid():
    searched_status = "invalid_status"

    res = requests.get(PET_URL+"/findByStatus", params={"status":searched_status})
    assert res.status_code == 400, f"Invalid status did not raise 400 error. Instead response code is: {res.status_code}"


# TC14: Updating existing pet
def test_update_pet(existing_pet):
    new_pet_data = existing_pet.copy()
    new_pet_data["name"] = "Newbie"

    res = requests.put(PET_URL, json=new_pet_data)
    assert res.status_code == 200, f"Updating existing pet was unsuccessful. Instead response is code: {res.status_code}"

    assert int(res.json()["id"]) == existing_pet["id"], f"Updated pet with wrong ID: {res.json()['message']}"

# TC14NF: Updating nonexistent pet
def test_update_pet_nonexistent(nonexistent_pet):
    new_pet_data = nonexistent_pet.copy()
    new_pet_data["name"] = "Newbie"

    res = requests.put(PET_URL, json=new_pet_data)
    assert res.status_code == 404, f"Nonexistent pet did not raise 404 error. Instead response code is: {res.status_code}"

# TC14N: Updating invalid pet
def test_update_pet_invalid(invalid_pet):
    new_pet_data = invalid_pet.copy()
    new_pet_data["name"] = "Newbie"

    res = requests.put(PET_URL, json=new_pet_data)
    assert res.status_code == 405, f"Invalid pet did not raise 405 error. Instead response is code: {res.status_code}"


# TC15: Deleting an existing pet
def test_delete_pet(existing_pet):
    time.sleep(1)
    res = requests.delete(PET_URL+"/"+str(existing_pet["id"]))
    assert res.status_code == 200, f"Deletion of existing pet was unsuccessful. Instead response is code: {res.status_code}"

    assert int(res.json()["message"]) == existing_pet["id"], f"Deleted pet with wrong ID: {res.json()['message']}"

# TC15NF: Deleting an existing pet
def test_delete_pet_nonexistent(nonexistent_pet):
    res = requests.delete(PET_URL+"/"+str(nonexistent_pet["id"]))
    assert res.status_code == 404, f"Nonexistent pet did not raise 404 error. Instead response code is: {res.status_code}"

# TC15N: Deleting with invalid pet
def test_delete_pet_invalid(invalid_pet):
    res = requests.delete(PET_URL+"/"+str(invalid_pet["id"]))
    assert res.status_code == 400, f"Invalid pet did not raise 405 error. Instead response is code: {res.status_code}"
