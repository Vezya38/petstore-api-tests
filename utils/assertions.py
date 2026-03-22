import allure

@allure.step("Check status code is {expected_status_code}")
def assert_status_code(response, expected_status_code):
    assert response.status_code == expected_status_code, (
        f"Expected status code {expected_status_code}, got {response.status_code}. "
        f"Response body: {response.text}"
    )

@allure.step("Check pet matches payload")
def assert_pet_matches_payload(actual_data, expected_payload):
    assert actual_data["id"] == expected_payload["id"]
    assert actual_data["name"] == expected_payload["name"]
    assert actual_data["status"] == expected_payload["status"]

@allure.step("Check user matches payload")
def assert_user_matches_payload(actual_data, expected_payload):
    assert actual_data["id"] == expected_payload["id"]
    assert actual_data["username"] == expected_payload["username"]
    assert actual_data["firstName"] == expected_payload["firstName"]
    assert actual_data["lastName"] == expected_payload["lastName"]
    assert actual_data["email"] == expected_payload["email"]
    assert actual_data["phone"] == expected_payload["phone"]
    assert actual_data["userStatus"] == expected_payload["userStatus"]

@allure.step("Check order matches payload")
def assert_order_matches_payload(actual_data, expected_payload):
    assert actual_data["id"] == expected_payload["id"]
    assert actual_data["petId"] == expected_payload["petId"]
    assert actual_data["quantity"] == expected_payload["quantity"]
    assert actual_data["status"] == expected_payload["status"]
    assert actual_data["complete"] == expected_payload["complete"]