import pytest
from playwright.sync_api import expect
from Pages.ProductsIndex import ProductsIndex
from Pages.Product_Details import ProductDetails
from Pages.Shopping_Cart import ShoppingCart
from Pages.Order_Details import OrderDetails

@pytest.mark.order(25)
def test_cancelled_order_details(page, base_url):

    print("\n========== TEST STARTED ==========")

    # Step 1: Login
    print("\nStep 1: Login")
    page.goto(f"{base_url}/auth")
    page.get_by_label("Username").fill("omkar")
    page.get_by_label("Password", exact=True).fill("omkar")
    page.get_by_role("button", name="Login").click()
    print("Login Successful")

    # Step 2: Place Order
    print("\nStep 2: Place Order")
    products = ProductsIndex(page)
    product = ProductDetails(page)
    cart = ShoppingCart(page)
    order = OrderDetails(page)

    products.open(base_url)
    products.open_product_details()
    product.add_to_cart.click()
    cart.open(base_url)
    cart.place_order.click()
    print("Order Placed Successfully")

    # Step 3: Cancel Order
    print("\nStep 3: Cancel Order")
    reason = "Ordered by mistake"
    order.cancel_order.click()
    page.locator("#cancelOrderModal").wait_for(state="visible")
    page.locator('textarea[name="cancellationReason"]').fill(reason)
    page.get_by_role("button", name="Yes, Cancel Order").click()
    print("Order Cancelled")

    # Step 4: Verify Cancellation Details
    print("\nStep 4: Verify Cancellation Details")
    expect(page.locator("p").filter(has_text=reason)).to_be_visible()
    expect(page.get_by_text("Refund Status")).to_be_visible()
    expect(page.get_by_text("NotApplicable")).to_be_visible()
    print("Cancellation Details Verified")

    print("\n========== TEST COMPLETED ==========")
