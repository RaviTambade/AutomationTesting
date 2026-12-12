import pytest
from playwright.sync_api import Page, expect


@pytest.mark.order(16)
def test_order_from_empty_cart(page: Page, base_url: str):

    print("\nStep 1: Login")

    page.goto(f"{base_url}/auth")

    page.get_by_label("Username").fill("omkar")
    page.get_by_label("Password", exact=True).fill("omkar")

    page.get_by_role("button", name="Login").click()

    print("\nStep 2: Open Shopping Cart")

    page.goto(f"{base_url}/ShoppingCart/Index")

    expect(
        page.get_by_role("heading", name="Shopping Cart")
    ).to_be_visible()

    print("\nStep 3: Clear Existing Cart")

    clear_button = page.get_by_role("button", name="Clear Cart")

    if clear_button.count() > 0:
        clear_button.click()

    print("\nStep 4: Verify Cart is Empty")

    expect(
        page.get_by_role("button", name="Place Order")
    ).to_have_count(0)

    expect(
        page.get_by_role("button", name="Update")
    ).to_have_count(0)

    print("\nStep 5: Verify Order Cannot Be Placed")

    expect(
        page.get_by_role("button", name="Clear Cart")
    ).to_have_count(0)

    print("\nEmpty Cart Order Test Passed")
