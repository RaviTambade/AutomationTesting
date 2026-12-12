import pytest
from playwright.sync_api import expect
from Pages.ProductsIndex import ProductsIndex
from Pages.Product_Details import ProductDetails
from Pages.Shopping_Cart import ShoppingCart
from Pages.Order_Details import OrderDetails

@pytest.mark.order(15)
def test_place_order(page, base_url):

    print("\n========== TEST STARTED ==========")

    # Step 1: Login
    print("\nStep 1: Login")
    page.goto(f"{base_url}/auth")
    page.get_by_label("Username").fill("omkar")
    page.get_by_label("Password", exact=True).fill("omkar")
    page.get_by_role("button", name="Login").click()
    print("Login Successful")

    # Step 2: Open Products
    print("\nStep 2: Open Products")
    products = ProductsIndex(page)
    products.open(base_url)
    products.open_product_details()
    print("Product Details Opened")

    # Step 3: Add Product to Cart
    print("\nStep 3: Add Product to Cart")
    product = ProductDetails(page)
    product.add_to_cart.click()
    print("Product Added to Cart")

    # Step 4: Place Order
    print("\nStep 4: Place Order")
    cart = ShoppingCart(page)
    cart.open(base_url)
    cart.place_order.click()
    print("Order Placed")

    # Step 5: Verify Order Details
    print("\nStep 5: Verify Order Details")
    order = OrderDetails(page)
    expect(order.heading).to_be_visible()
    expect(order.status).to_be_visible()
    print("Order Details Verified")

    # Step 6: Verify Success Message
    print("\nStep 6: Verify Success Message")
    expect(page.get_by_role("alert")).to_contain_text("was placed successfully")
    print("Order Success Message Verified")

    print("\n========== TEST COMPLETED ==========")
