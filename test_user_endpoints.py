import pytest
import requests

USER_URL = "https://petstore.swagger.io/v2/user"

raw_user_data1 = {
    "id": 1,
    "username": "user",
    "firstName": "User",
    "lastName": "Zero",
    "email": "user@zero.com",
    "password": "asdfsecure",
    "phone": "123456789",
    "userStatus": 0
 }

raw_user_data2 = {
    "id": 2,
    "username": "user2",
    "firstName": "User",
    "lastName": "Two",
    "email": "user@two.com",
    "password": "qwertysecure",
    "phone": "987654321",
    "userStatus": 0
}

# TC1: Creating user using correct data
def test_create_user():
    res = requests.post(USER_URL, json=raw_user_data1)
    assert res.status_code == 200, f"User creation failed with code: {res.status_code}"

    assert int(res.json()["message"]) == raw_user_data1["id"], f"User created with wrong ID: {res.json()['message']}"

    requests.delete(f"{USER_URL}/{raw_user_data1['username']}")


# TC1N: Creating user using incomplete data
def test_create_user_incomplete_data():
    user_data_no_email = raw_user_data1.copy()
    user_data_no_email.pop("email")

    res = requests.post(USER_URL, json=user_data_no_email)
    assert res.status_code == 400, f"Error 400 was not raised despite receiving incomplete data. Response code: {res.status_code}"


# TC2: Creating multiple users with an array using correct data
def test_create_users_with_array():
    user_array = [raw_user_data1, raw_user_data2]

    res = requests.post(USER_URL+"/createWithArray", json=user_array)
    assert res.status_code == 200, f"Users creation failed with code: {res.status_code}"

    assert res.json()["message"] == "ok", f"Unexpected server response: {res.json()['message']}"

    requests.delete(f"{USER_URL}/{raw_user_data1['username']}")
    requests.delete(f"{USER_URL}/{raw_user_data2['username']}")

# TC2N: Creating multiple users with an array using incomplete data
def test_create_users_with_array_incomplete_data():
    user1_data_no_username = raw_user_data1.copy()
    user1_data_no_username.pop("username")
    user_array = [user1_data_no_username, raw_user_data2]

    res = requests.post(USER_URL+"/createWithArray", json=user_array)
    assert res.status_code == 400, f"Error was not raised despite receiving incomplete data. Response code: {res.status_code}"


# TC3: Creating multiple users with a list using correct data
def test_create_users_with_list():
    user_array = [raw_user_data1, raw_user_data2]
    res = requests.post(USER_URL+"/createWithList", json=user_array)

    assert res.status_code == 200, f"Users creation failed with code: {res.status_code}"

    assert res.json()["message"] == "ok", f"Unexpected server response: {res.json()['message']}"

    requests.delete(f"{USER_URL}/{raw_user_data1['username']}")
    requests.delete(f"{USER_URL}/{raw_user_data2['username']}")


# TC3N: Creating multiple users with a list using incomplete data
def test_create_users_with_list_incomplete_data():
    user1_data_no_id = raw_user_data1.copy()
    user1_data_no_id.pop("id")
    user_array = [user1_data_no_id, raw_user_data2]

    res = requests.post(USER_URL+"/createWithList", json=user_array)
    assert res.status_code == 400, f"Error was not raised despite receiving incomplete data. Response code: {res.status_code}"


# TC4: Getting existing user by username
def test_get_user(existing_user):
    res = requests.get(USER_URL+"/"+existing_user["username"])
    assert res.status_code == 200, f"Existing user not found. Instead response code is {res.status_code}"

    assert res.json()["username"] == existing_user["username"], f"Found username does not match: {res.json()['message']}"

# TC4NF: Trying to get nonexistent user by username
def test_get_user_nonexistent(nonexistent_user):
    res = requests.get(USER_URL+"/"+nonexistent_user["username"])
    assert res.status_code == 404, f"Nonexistent user did not raise 404 error. Instead response code is: {res.status_code}"

# TC4N: Trying to get user using invalid username
def test_get_user_invalid_username(invalid_user):
    res = requests.get(USER_URL+"/"+invalid_user["username"])
    assert res.status_code == 400, f"Invalid username did not raise 400 error. Instead response is code: {res.status_code}"


# TC5: Logging existing user into the system
def test_user_login(existing_user):
    params = {
        "username": existing_user["username"],
        "password": existing_user["password"]
    }

    res = requests.get(USER_URL+"/login", params=params)
    assert res.status_code == 200, f"Existing user unable to login. Instead response is code: {res.status_code}"

    assert res.json()["message"] is not None, f"Missing user session."

# TC5N: Logging existing user into the system with wrong password
def test_user_login_wrong_password(existing_user):
    params = {
        "username": existing_user["username"],
        "password": "wrong_password"
    }

    res = requests.get(USER_URL+"/login", params=params)
    assert res.status_code == 400, f"Wrong password was not detected. Instead response is code: {res.status_code}"


# TC6: Logging out
def test_user_logout(existing_user):
    res = requests.get(USER_URL+"/logout")
    assert res.status_code == 200, f"Logging out was not succesful. Instead response is code: {res.status_code}"

    assert res.json()["message"] == "ok", f"Unexpected server response: {res.json()['message']}"

# TC6N: Logging out called with wrong method
def test_user_logout_bad_request(existing_user):
    res = requests.put(USER_URL+"/logout")
    assert res.status_code == 405, f"Unexpected status code: {res.status_code}"


# TC7: Updating existing user
def test_update_user(existing_user):
    new_user_data = existing_user.copy()
    new_user_data["email"] = "newmail@gmail.com"

    res = requests.put(USER_URL+"/"+existing_user["username"], json=new_user_data)
    assert res.status_code == 200, f"Updating existing user was unsuccessful. Instead response is code: {res.status_code}"

    assert int(res.json()["message"]) == existing_user["id"], f"Updated user with wrong ID: {res.json()['message']}"

# TC7NF: Updating nonexistent user
def test_update_user_nonexistent(nonexistent_user):
    new_user_data = nonexistent_user.copy()
    new_user_data["email"] = "newmail@gmail.com"
    res = requests.put(USER_URL + "/" + nonexistent_user["username"], json=new_user_data)
    assert res.status_code == 404, f"Nonexistent user did not raise 404 error. Instead response code is: {res.status_code}"

# TC7N: Updating invalid user
def test_update_user_invalid(invalid_user):
    new_user_data = invalid_user.copy()
    new_user_data["email"] = "newmail@gmail.com"
    res = requests.put(USER_URL + "/" + invalid_user["username"], json=new_user_data)
    assert res.status_code == 400, f"Invalid username did not raise 400 error. Instead response is code: {res.status_code}"


# TC8: Deleting an existing user
def test_delete_user(existing_user):
    res = requests.delete(USER_URL+"/"+existing_user["username"])
    assert res.status_code == 200, f"Deletion of existing user was unsuccessful. Instead response is code: {res.status_code}"

    assert res.json()["message"] == existing_user["username"], f"Deleted user with wrong username: {res.json()['message']}"

# TC8NF: Deleting an existing user
def test_delete_user_nonexistent(nonexistent_user):
    res = requests.delete(USER_URL+"/"+nonexistent_user["username"])
    assert res.status_code == 404, f"Nonexistent user did not raise 404 error. Instead response code is: {res.status_code}"

# TC8N: Deleting with invalid username
def test_delete_user_invalid(invalid_user):
    res = requests.delete(USER_URL + "/" + invalid_user["username"])
    assert res.status_code == 400, f"Invalid username did not raise 400 error. Instead response is code: {res.status_code}"
