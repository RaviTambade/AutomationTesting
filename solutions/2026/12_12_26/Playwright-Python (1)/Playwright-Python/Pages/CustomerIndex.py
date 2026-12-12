from playwright.sync_api import Page


class CustomerIndex:

    def __init__(self, page: Page) -> None:
        self.page = page
        self.customer = page.get_by_role("columnheader", name="Customer")
        self.company = page.get_by_role("columnheader", name="Company")
        self.contact = page.get_by_role("columnheader", name="Contact")
        self.status = page.get_by_role("columnheader", name="Status")
        self.search = page.get_by_placeholder("Search name, company, or email")
        self.search_button = page.get_by_role("button", name="Search")
        self.clear = page.get_by_role("link", name="Clear")
        self.view_record = page.get_by_role("link", name="View record")

    def open(self, base_url: str) -> None:
        self.page.goto(f"{base_url}/Customers/Index")

    def submit(self, search: str) -> None:
        self.search.fill(search)
        self.search_button.click()