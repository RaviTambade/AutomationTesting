from playwright.sync_api import Page


class OrderIndex:

    def __init__(self, page: Page):
        self.page = page
        self.heading = page.get_by_role("heading", name="My Orders")
        self.continue_shopping = page.get_by_role("link", name="Continue shopping")
        self.order = page.get_by_role("columnheader", name="Order")
        self.date = page.get_by_role("columnheader", name="Date (UTC)")
        self.items = page.get_by_role("columnheader", name="Items")
        self.total = page.get_by_role("columnheader", name="Total")
        self.status = page.get_by_role("columnheader", name="Status")
        self.details = page.get_by_role("link", name="Details")

    def open(self, base_url: str):
        self.page.goto(f"{base_url}/OrderProcessing/Index")