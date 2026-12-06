import os
import pytest

@pytest.fixture(scope="session")
def base_url():

    value = os.environ.get("BASE_URL", "http://localhost:5282")

    if not value:
        pytest.fail("Set BASE_URL to the test application's URL")

    return value