
import os
import pytest

from Pages.ProductsIndex import ProductsIndex
from Pages.Product_Details import ProductDetails
from Pages.Shopping_Cart import ShoppingCart


@pytest.fixture(scope="session")
def base_url():

    value = os.environ.get(
        "BASE_URL",
        "http://localhost:5282").strip()

    if not value:
        pytest.fail("Set BASE_URL to the test application's URL")

    return value


@pytest.fixture
def login(page, base_url):

    print("\nStep 1: Login")

    page.goto(f"{base_url}/auth")
    page.get_by_label("Username").fill("omkar")
    page.get_by_label("Password", exact=True).fill("omkar")
    page.get_by_role("button", name="Login").click()

    print("Login Successful")

    return page


@pytest.fixture
def placed_order(login, base_url):

    print("\nStep 2: Place Order")

    products = ProductsIndex(login)
    product = ProductDetails(login)
    cart = ShoppingCart(login)

    products.open(base_url)
    products.open_product_details()
    product.add_to_cart.click()

    cart.open(base_url)
    cart.place_order.click()

    print("Order Placed Successfully")

    return login
