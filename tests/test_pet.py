import pytest, allure
from data.factories import create_pet_payload
from utils.assertions import assert_pet_matches_payload, assert_status_code
from utils.helpers import generate_unique_id

@allure.title("Create pet successfully")
@pytest.mark.smoke
@pytest.mark.positive
def test_create_pet(api):
    with allure.step("Create pet payload"):
        payload = create_pet_payload()

    with allure.step("Send POST /pet request"):
        response = api.post("/pet", json=payload)

    assert_status_code(response, 200)

    with allure.step("Validate response body matches payload"):
        data = response.json()
        assert_pet_matches_payload(data, payload)


@allure.title("Create pet and retrieve it by ID")
@pytest.mark.smoke
@pytest.mark.positive
def test_create_and_get_pet_by_id(api):
    with allure.step("Create pet payload"):
        payload = create_pet_payload()

    with allure.step("Send POST /pet request"):
        create_response = api.post("/pet", json=payload)

    assert_status_code(create_response, 200)

    with allure.step("Send GET /pet/{id} request"):
        get_response = api.get(f"/pet/{payload['id']}")

    assert_status_code(get_response, 200)

    with allure.step("Validate retrieved pet matches payload"):
        data = get_response.json()
        assert_pet_matches_payload(data, payload)


@allure.title("Get non-existing pet returns 404")
@pytest.mark.negative
def test_get_non_existing_pet_returns_404(api):
    with allure.step("Generate non-existing pet ID"):
        pet_id = generate_unique_id()

    with allure.step("Send GET /pet/{id} request"):
        response = api.get(f"/pet/{pet_id}")

    assert_status_code(response, 404)

    with allure.step("Validate error message"):
        data = response.json()
        assert data["message"] == "Pet not found"