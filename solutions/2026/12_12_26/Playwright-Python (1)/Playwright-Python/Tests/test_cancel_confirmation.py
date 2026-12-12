import pytest
from playwright.sync_api import expect
from Pages.ProductsIndex import ProductsIndex
from Pages.Product_Details import ProductDetails
from Pages.Shopping_Cart import ShoppingCart
from Pages.Order_Details import OrderDetails

@pytest.mark.order(23)
def test_cancel_confirmation(page, base_url):

    # Step 1: Login
    page.goto(f"{base_url}/auth")
    page.get_by_label("Username").fill("omkar")
    page.get_by_label("Password", exact=True).fill("omkar")
    page.get_by_role("button", name="Login").click()

    # Step 2: Create Page Objects
    products = ProductsIndex(page)
    product = ProductDetails(page)
    cart = ShoppingCart(page)
    order = OrderDetails(page)

    # Step 3: Select Product
    products.open(base_url)
    products.open_product_details()
    product.add_to_cart.click()

    # Step 4: Place Order
    cart.open(base_url)
    cart.place_order.click()

    # Step 5: Verify Placed Order
    expect(order.heading).to_be_visible()
    expect(order.status).to_be_visible()

    # Step 6: Cancel Order
    order.cancel_order.click()
    expect(page.locator("#cancelOrderModal")).to_be_visible()

    # Step 7: Enter Cancellation Reason
    page.locator('textarea[name="cancellationReason"]').fill("Testing cancellation confirmation")

    # Step 8: Confirm Cancellation
    page.get_by_role("button", name="Yes, Cancel Order").click()

    # Step 9: Verify Success Message
    expect(page.get_by_role("alert")).to_contain_text("was cancelled")
