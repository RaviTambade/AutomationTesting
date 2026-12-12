import pytest
from playwright.sync_api import expect


@pytest.mark.order(3)
def test_empty_login(page, base_url):

    print("\nStep 1: Open Login Page")

    page.goto(f"{base_url}/auth")

    print("Step 2: Keep Username and Password Empty")

    page.get_by_label("Username").fill("")
    page.get_by_label("Password", exact=True).fill("")

    print("Step 3: Click Login Button")

    page.get_by_role("button", name="Login").click()

    print("Step 4: Verify Login Page")

    expect(page).to_have_url(f"{base_url}/auth")

    print("Empty Login Test Passed")
