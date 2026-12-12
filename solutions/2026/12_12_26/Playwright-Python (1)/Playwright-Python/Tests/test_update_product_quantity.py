import pytest
from playwright.sync_api import expect
from Pages.ProductsIndex import ProductsIndex
from Pages.Product_Details import ProductDetails
from Pages.Shopping_Cart import ShoppingCart

@pytest.mark.order(11)
def test_update_product_quantity(page, base_url):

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

    # Step 4: Update Quantity
    print("\nStep 4: Update Product Quantity")
    quantity = page.locator('input[type="number"]').first
    quantity.fill("2")
    cart.update_button.click()
    print("Quantity Updated")

    # Step 5: Verify Quantity
    print("\nStep 5: Verify Updated Quantity")
    expect(quantity).to_have_value("2")
    print("Updated Quantity Verified")

    print("\n========== TEST COMPLETED ==========")

