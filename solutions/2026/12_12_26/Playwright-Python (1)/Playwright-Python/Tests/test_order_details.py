import pytest
from playwright.sync_api import Page, expect


@pytest.mark.order(18)
def test_order_details_page_is_available(page: Page, base_url: str):

    print("\nStep 1: Login")

    page.goto(f"{base_url}/auth")

    page.get_by_label("Username").fill("omkar")
    page.get_by_label("Password", exact=True).fill("omkar")

    page.get_by_role("button", name="Login").click()

    expect(page.get_by_text("Signed in as")).to_be_visible()

    print("\nStep 2: Open My Orders")

    page.goto(f"{base_url}/orders")

    expect(
        page.get_by_role("heading", name="My Orders")
    ).to_be_visible()

    print("\nStep 3: Select Order ID 109")

    order_row = page.locator("tr").filter(
        has_text="109"
    ).first

    expect(order_row).to_be_visible()

    print("\nStep 4: Click View Details")

    order_row.get_by_role("link", name="View Details").click()

    print("\nStep 5: Verify Order Details")

    expect(page.locator("body")).to_contain_text("Order #109")

    print("\nOrder Details Test Passed")
