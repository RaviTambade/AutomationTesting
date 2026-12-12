import pytest
from playwright.sync_api import Page, expect


@pytest.mark.order(1)
def test_login_page_is_available(page: Page, base_url: str) -> None:

    page.goto(f"{base_url}/Auth/Login")
    expect(page).to_have_title("Login - PortalApp")
    expect(page.get_by_label("Username")).to_be_visible()
    expect(page.get_by_label("Password")).to_be_visible()
    expect(page.get_by_role("button",name="Login")).to_be_enabled()