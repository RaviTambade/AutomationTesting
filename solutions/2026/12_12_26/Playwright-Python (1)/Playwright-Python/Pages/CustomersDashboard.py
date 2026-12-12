from playwright.sync_api import Page


class Dashboard:

    def __init__(self, page: Page) -> None:
        self.page = page
        self.total_customers = page.get_by_text("Total customers")
        self.active_customers = page.get_by_text("Active customers")
        self.open_leads = page.get_by_text("Open leads")
        self.follow_ups = page.get_by_text("Follow-ups due")
        self.view_customers = page.get_by_role("link", name="View customers")
        self.recent_activity = page.get_by_role("heading", name="Recent customer activity")
        self.open_crm = page.get_by_role("link", name="Open CRM")

    def open(self, base_url: str) -> None:
        self.page.goto(f"{base_url}/Dashboard/Index")