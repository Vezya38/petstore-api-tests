import pytest, allure
from data.factories import create_order_payload, create_pet_payload
from utils.assertions import assert_order_matches_payload, assert_status_code
from utils.helpers import generate_unique_id

@allure.title("Create order and retrieve it by ID")
@pytest.mark.smoke
@pytest.mark.positive
def test_create_and_get_order(api):
    with allure.step("Create pet payload"):
        pet_payload = create_pet_payload()

    with allure.step("Create pet via POST /pet"):
        create_pet_response = api.post("/pet", json=pet_payload)

    assert_status_code(create_pet_response, 200)

    with allure.step("Create order payload"):
        order_payload = create_order_payload(pet_payload["id"])

    with allure.step("Send POST /store/order request"):
        create_order_response = api.post("/store/order", json=order_payload)

    assert_status_code(create_order_response, 200)

    with allure.step("Send GET /store/order/{id} request"):
        get_order_response = api.get(f"/store/order/{order_payload['id']}")

    assert_status_code(get_order_response, 200)

    with allure.step("Validate retrieved order matches payload"):
        data = get_order_response.json()
        assert_order_matches_payload(data, order_payload)


@allure.title("Get non-existing order returns 404")
@pytest.mark.negative
def test_get_non_existing_order_returns_404(api):
    with allure.step("Generate non-existing order ID"):
        order_id = generate_unique_id()

    with allure.step("Send GET /store/order/{id} request"):
        response = api.get(f"/store/order/{order_id}")

    assert_status_code(response, 404)

    with allure.step("Validate error message"):
        data = response.json()
        assert data["message"] == "Order not found"