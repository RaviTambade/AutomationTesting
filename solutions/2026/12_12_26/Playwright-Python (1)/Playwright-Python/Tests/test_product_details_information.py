import pytest
from playwright.sync_api import expect
from Pages.ProductsIndex import ProductsIndex
from Pages.Product_Details import ProductDetails

@pytest.mark.order(7)
def test_product_details_information(page, base_url):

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

    products.open(base_url)
    products.open_product_details()
    print("Product Details Page Opened")

    # Step 3: Verify Product Information
    print("\nStep 3: Verify Product Information")
    expect(product.product_name).to_be_visible()
    expect(product.product_id).to_be_visible()
    expect(product.description).to_be_visible()
    expect(product.price).to_be_visible()
    expect(product.stock).to_be_visible()

    print("All Product Information Verified")
    print("\n========== TEST COMPLETED ==========")
