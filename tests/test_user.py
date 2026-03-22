import pytest, allure
from data.factories import create_user_payload
from utils.assertions import assert_status_code, assert_user_matches_payload
from utils.helpers import generate_unique_id


@allure.title("Create user and retrieve by username")
@pytest.mark.smoke
@pytest.mark.positive
def test_create_and_get_user_by_username(api):
    with allure.step("Create user payload"):
        payload = create_user_payload()

    with allure.step("Send POST /user request"):
        create_response = api.post("/user", json=payload)

    assert_status_code(create_response, 200)

    with allure.step("Send GET /user/{username} request"):
        get_response = api.get(f"/user/{payload['username']}")

    assert_status_code(get_response, 200)

    with allure.step("Validate retrieved user matches payload"):
        data = get_response.json()
        assert_user_matches_payload(data, payload)


@allure.title("Get non-existing user returns 404")
@pytest.mark.negative
def test_get_non_existing_user_returns_404(api):
    with allure.step("Generate non-existing username"):
        username = f"user_{generate_unique_id()}"

    with allure.step("Send GET /user/{username} request"):
        response = api.get(f"/user/{username}")

    assert_status_code(response, 404)

    with allure.step("Validate error message"):
        data = response.json()
        assert data["message"] == "User not found"

