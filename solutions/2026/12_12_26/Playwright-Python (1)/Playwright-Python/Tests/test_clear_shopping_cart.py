import pytest
from playwright.sync_api import expect
from Pages.ProductsIndex import ProductsIndex
from Pages.Product_Details import ProductDetails
from Pages.Shopping_Cart import ShoppingCart

@pytest.mark.order(14)
def test_clear_shopping_cart(page, base_url):

    print("\n========== TEST STARTED ==========")

    # Step 1: Login
    print("\nStep 1: Login")
    page.goto(f"{base_url}/auth")
    page.get_by_label("Username").fill("omkar")
    page.get_by_label("Password", exact=True).fill("omkar")
    page.get_by_role("button", name="Login").click()
    print("Login Successful")

    # Step 2: Add Product to Cart
    print("\nStep 2: Add Product to Cart")
    products = ProductsIndex(page)
    product = ProductDetails(page)
    cart = ShoppingCart(page)

    products.open(base_url)
    products.open_product_details()
    product.add_to_cart.click()
    print("Product Added to Cart")

    # Step 3: Open Shopping Cart
    print("\nStep 3: Open Shopping Cart")
    cart.open(base_url)
    print("Shopping Cart Opened")

    # Step 4: Clear Cart
    print("\nStep 4: Clear Cart")
    cart.clear_cart.click()
    print("Clear Cart Clicked")

    # Step 5: Verify Empty Cart
    print("\nStep 5: Verify Empty Cart")
    expect(cart.empty_message).to_be_visible()
    print("Shopping Cart is Empty")

    print("\n========== TEST COMPLETED ==========")
