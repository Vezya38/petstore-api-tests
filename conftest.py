import pytest

from api.client import ApiClient

@pytest.fixture(scope="session")
def api():
    return ApiClient(base_url="https://petstore.swagger.io/v2")