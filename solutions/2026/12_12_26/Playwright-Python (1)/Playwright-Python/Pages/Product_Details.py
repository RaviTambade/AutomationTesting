from playwright.sync_api import Page


class ProductDetails:

    def __init__(self, page: Page) -> None:
        self.page = page
        self.product_name = page.get_by_role("heading", name="Gerbera")
        self.product_id = page.get_by_text("Product ID")
        self.description = page.get_by_text("Description")
        self.price = page.get_by_text("Price")
        self.stock = page.get_by_text("Stock")
        self.add_to_cart = page.get_by_role("button", name="Add to Cart")
        self.back_to_products = page.get_by_role("link", name="Back to Products")

    def open(self, base_url: str) -> None:
        self.page.goto(f"{base_url}/Products/Details/12")