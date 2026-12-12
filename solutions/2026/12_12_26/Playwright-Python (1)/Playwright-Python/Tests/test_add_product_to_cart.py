import pytest
from playwright.sync_api import expect
from Pages.ProductsIndex import ProductsIndex
from Pages.Product_Details import ProductDetails
from Pages.Shopping_Cart import ShoppingCart

@pytest.mark.order(9)
def test_add_product_to_cart(page, base_url):

    print("\n========== TEST STARTED ==========")

    # Step 1: Login
    print("\nStep 1: Login")
    page.goto(f"{base_url}/auth")
    page.get_by_label("Username").fill("omkar")
    page.get_by_label("Password", exact=True).fill("omkar")
    page.get_by_role("button", name="Login").click()
    print("Login Successful")

    # Step 2: Open Product Details
    print("\nStep 2: Open Product Details")
    products = ProductsIndex(page)
    product = ProductDetails(page)
    cart = ShoppingCart(page)

    products.open(base_url)
    products.open_product_details()
    print("Product Details Opened")

    # Step 3: Add Product to Cart
    print("\nStep 3: Add Product to Cart")
    product.add_to_cart.click()
    print("Add to Cart Clicked")

    # Step 4: Open Shopping Cart
    print("\nStep 4: Open Shopping Cart")
    cart.open(base_url)
    print("Shopping Cart Opened")

    # Step 5: Verify Product in Cart
    print("\nStep 5: Verify Product in Cart")
    expect(page.get_by_text("Gerbera")).to_be_visible()
    print("Product Found in Cart")

    print("\n========== TEST COMPLETED ==========")
