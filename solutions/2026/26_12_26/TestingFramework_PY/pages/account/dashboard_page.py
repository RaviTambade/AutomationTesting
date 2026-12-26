from playwright.sync_api import Page
from core.base_page import BasePage


class DashboardPage(BasePage):
    """Page Object for the authenticated customer dashboard."""

    DASHBOARD = "#dashboard"
    CUSTOMER_NAME = "#customerName"
    LOGOUT_BUTTON = "#logoutButton"

    def __init__(self, page: Page):
        super().__init__(page)

    def is_loaded(self) -> None:
        self.expect_visible(self.DASHBOARD)

    def customer_name(self):
        return self.page.locator(self.CUSTOMER_NAME).inner_text()

    def logout(self) -> None:
        self.click(self.LOGOUT_BUTTON)
