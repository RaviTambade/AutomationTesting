import pytest
from playwright.sync_api import Page, expect


@pytest.mark.order(28)
def test_unauthorized_access(page: Page, base_url: str):

    print("\nStep 1: Clear Browser Cookies")

    page.context.clear_cookies()

    print("\nStep 2: Open Order Details without Login")

    page.goto(f"{base_url}/OrderProcessing/Details/1")

    print("\nStep 3: Verify Login Redirect")

    expect(page).to_have_url(f"{base_url}/auth")

    print("\nUnauthorized Access Test Passed")
