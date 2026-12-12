import pytest
from playwright.sync_api import Page, expect


@pytest.mark.order(12)
def test_invalid_quantity(page: Page, base_url: str):

    print("\nStep 1: Login")

    page.goto(f"{base_url}/auth")

    page.get_by_label("Username").fill("omkar")
    page.get_by_label("Password", exact=True).fill("omkar")
    page.get_by_role("button", name="Login").click()

    print("\nStep 2: Open Product Details")

    page.goto(f"{base_url}/Products/Details/12")

    print("\nStep 3: Add Product to Cart")

    page.get_by_role("button", name="Add to Cart").click()

    print("\nStep 4: Open Shopping Cart")

    page.goto(f"{base_url}/ShoppingCart/Index")

    print("\nStep 5: Enter Invalid Quantity")

    quantity = page.get_by_role("spinbutton").first
    quantity.fill("999999")

    page.get_by_role("button", name="Update").first.click()

    print("\nStep 6: Verify Error Message")

    expect(
        page.locator("body")
    ).to_contain_text("available.")

    print("\nInvalid Quantity Test Passed")
