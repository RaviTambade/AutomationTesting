import re
import pytest
from playwright.sync_api import expect

from config.settings import TEST_EMAIL, TEST_PASSWORD
from pages.account.dashboard_page import DashboardPage


@pytest.mark.smoke
@pytest.mark.authentication
def test_TC_LOGIN_001_valid_login(login_page):
    """Valid registered customer credentials should open the dashboard."""
    login_page.login(TEST_EMAIL, TEST_PASSWORD)

    expect(login_page.page).to_have_url(re.compile(r".*/dashboard$"))
    dashboard = DashboardPage(login_page.page)
    dashboard.is_loaded()
    assert dashboard.customer_name() == "Rahul"


@pytest.mark.regression
@pytest.mark.authentication
def test_TC_LOGIN_002_invalid_password_shows_error(login_page):
    """An incorrect password must not authenticate the customer."""
    login_page.login(TEST_EMAIL, "WrongPassword123")

    expect(login_page.page.locator("#errorMessage")).to_be_visible()
    expect(login_page.page.locator("#errorMessage")).to_contain_text(
        "Invalid email or password"
    )
    expect(login_page.page).to_have_url(re.compile(r".*/login$"))


@pytest.mark.regression
@pytest.mark.authentication
def test_TC_LOGIN_003_dashboard_requires_authentication(page):
    """An unauthenticated visitor must be redirected to login."""
    from config.settings import BASE_URL

    page.goto(f"{BASE_URL}/dashboard")
    expect(page).to_have_url(f"{BASE_URL}/login")
