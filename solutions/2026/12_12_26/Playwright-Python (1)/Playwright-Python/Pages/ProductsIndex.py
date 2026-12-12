from playwright.sync_api import Page

class ProductsIndex:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.heading = page.get_by_role("heading", name="Products")
        self.product_name = page.get_by_role("heading", name="Gerbera")
        self.product_details = page.get_by_role("link", name="Details").first

    def open(self, base_url: str) -> None:
        self.page.goto(f"{base_url}/Products")

    def open_product_details(self) -> None:
        self.product_details.click()