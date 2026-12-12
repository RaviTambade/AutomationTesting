import pytest
from playwright.sync_api import Page, expect


@pytest.mark.order(2)
def test_invalid_login(page: Page, base_url: str):

    print("\nStep 1: Open Login Page")

    page.goto(f"{base_url}/auth")

    print("\nStep 2: Enter Invalid Username and Password")

    page.get_by_label("Username").fill("wronguser")
    page.get_by_label("Password", exact=True).fill("wrongpassword")

    print("\nStep 3: Click Login Button")

    page.get_by_role("button", name="Login").click()

    print("\nStep 4: Verify Login Failed")

    # Verify user remains on Login page
    expect(page).to_have_url(f"{base_url}/auth")

    # Verify error message
    expect(
        page.get_by_text("Invalid username or password.")
    ).to_be_visible()

    print("\nInvalid Login Test Passed")
