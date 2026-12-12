import pytest
from playwright.sync_api import Page, expect
from Pages.Shopping_Cart import ShoppingCart


@pytest.mark.order(10)
def test_shopping_cart(page: Page, base_url: str):

    print("\nStep 1: Login")

    page.goto(f"{base_url}/auth")

    page.get_by_label("Username").fill("omkar")
    page.get_by_label("Password", exact=True).fill("omkar")

    page.get_by_role("button", name="Login").click()

    expect(page.get_by_text("Signed in as")).to_be_visible()

    page.wait_for_timeout(1500)

    print("\nStep 2: Open Shopping Cart")

    cart = ShoppingCart(page)
    cart.open(base_url)

    expect(cart.heading).to_be_visible()

    print("\nStep 3: Clear Existing Cart")

    clear_button = page.get_by_role("button", name="Clear Cart")

    if clear_button.count() > 0:
        clear_button.click()
        page.wait_for_timeout(1500)

    print("Existing Cart Cleared")

    print("\nStep 4: Verify Cart Count is Zero")

    expect(page.locator("#cartCount")).to_have_text("0")

    page.wait_for_timeout(1500)

    print("\nStep 5: Open Products Page")

    page.goto(f"{base_url}/Products")

    page.wait_for_timeout(1500)

    print("\nStep 6: Add Product to Cart")

    add_to_cart = page.get_by_role(
        "button",
        name="Add to Cart"
    ).first

    add_to_cart.scroll_into_view_if_needed()
    page.wait_for_timeout(1000)

    add_to_cart.click()

    page.wait_for_timeout(2000)

    print("\nStep 7: Verify Cart Count")

    expect(page.locator("#cartCount")).to_have_text("1")

    print("\nStep 8: Verify Shopping Cart")

    expect(cart.heading).to_be_visible()

    expect(page.locator("table tbody tr").first).to_be_visible()

    print("\nStep 9: Verify Quantity")

    expect(page.get_by_role("spinbutton").first).to_have_value("1")

    print("\nStep 10: Verify Update and Remove Buttons")

    expect(cart.update_button).to_be_visible()
    expect(cart.remove_button).to_be_visible()

    print("\nShopping Cart Test Passed")
