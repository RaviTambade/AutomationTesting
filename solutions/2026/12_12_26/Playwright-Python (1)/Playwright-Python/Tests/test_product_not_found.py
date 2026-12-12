import pytest
from playwright.sync_api import Page, expect, Error as PlaywrightError


@pytest.mark.order(8)
def test_product_not_found(page: Page, base_url: str):

    print("\nStep 1: Open Invalid Product URL")

    product_url = f"{base_url}/Products/Details/999999"

    response_status = None

    def capture_response(response):
        nonlocal response_status

        if response.url == product_url:
            response_status = response.status

    page.on("response", capture_response)

    try:
        page.goto(product_url)

    except PlaywrightError:
        print("404 navigation error captured")

    print("\nStep 2: Verify HTTP Status")

    print("Status Code:", response_status)

    assert response_status == 404

    print("\nStep 3: Browser URL")

    print(page.url)

    print("\nProduct Not Found Test Passed")
