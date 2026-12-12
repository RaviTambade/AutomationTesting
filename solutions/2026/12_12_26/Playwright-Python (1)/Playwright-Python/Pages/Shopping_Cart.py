from playwright.sync_api import Page


class ShoppingCart:

    def __init__(self, page: Page) -> None:
        self.page = page
        self.heading = page.get_by_role("heading", name="Shopping Cart")
        self.empty_message = page.get_by_text("Your cart is empty.")
        self.update_button = page.get_by_role("button", name="Update").first
        self.remove_button = page.get_by_role("button", name="Remove").first
        self.place_order = page.get_by_role("button", name="Place Order")
        self.my_orders = page.get_by_role("link", name="My Orders").last
        self.clear_cart = page.get_by_role("button", name="Clear Cart")

    def open(self, base_url: str) -> None:
        self.page.goto(f"{base_url}/ShoppingCart/Index")