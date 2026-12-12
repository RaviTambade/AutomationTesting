from playwright.sync_api import Page


class CustomerDetails:

    def __init__(self, page: Page) -> None:
        self.page = page
        self.fullname = page.get_by_role("heading", name="Anish Adak")
        self.company = page.get_by_text("Northwind Traders")
        self.status = page.get_by_text("Status")
        self.email = page.get_by_text("Email")
        self.phone = page.get_by_text("Phone")
        self.notes = page.get_by_text("Relationship notes")
        self.back_to_customers = page.get_by_role("link", name="Back to Customers")

    def open(self, base_url: str) -> None:
        self.page.goto(f"{base_url}/Customers/Details/45")