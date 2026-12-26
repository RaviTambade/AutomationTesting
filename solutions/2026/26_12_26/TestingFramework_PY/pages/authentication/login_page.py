from playwright.sync_api import Page
from core.base_page import BasePage


class LoginPage(BasePage):
    """Page Object for the customer login page."""

    EMAIL = "#email"
    PASSWORD = "#password"
    LOGIN_BUTTON = "#loginButton"
    ERROR_MESSAGE = "#errorMessage"

    def __init__(self, page: Page):
        super().__init__(page)

    def open(self, base_url: str) -> None:
        self.navigate(f"{base_url}/login")

    def login(self, email: str, password: str) -> None:
        self.fill(self.EMAIL, email)
        self.fill(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)
