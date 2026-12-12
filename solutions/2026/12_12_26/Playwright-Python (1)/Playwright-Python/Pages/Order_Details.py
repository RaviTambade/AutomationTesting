from playwright.sync_api import Page

class OrderDetails:

    def __init__(self, page: Page) -> None:
        self.page = page
        self.heading = page.locator("h5").filter(has_text="Order #")
        self.status = page.get_by_text("Placed").first
        self.cancel_order = page.get_by_role("button", name="Cancel Order")

    def open(self, base_url: str, order_id: int) -> None:
        self.page.goto(f"{base_url}/orders/Details/{order_id}")