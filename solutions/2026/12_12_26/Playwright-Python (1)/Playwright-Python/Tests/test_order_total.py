import pytest
from playwright.sync_api import expect
from Pages.ProductsIndex import ProductsIndex
from Pages.Product_Details import ProductDetails
from Pages.Shopping_Cart import ShoppingCart

@pytest.mark.order(19)
def test_order_total(page, base_url):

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

    products.open(base_url)
    products.open_product_details()
    product.add_to_cart.click()
    cart.open(base_url)
    cart.place_order.click()
    print("Order Placed Successfully")

    # Step 3: Verify Order Total
    print("\nStep 3: Verify Order Total")
    expect(page.get_by_role("heading", name="Order Total")).to_be_visible()
    print("Order Total Verified")

    print("\n========== TEST COMPLETED ==========")
