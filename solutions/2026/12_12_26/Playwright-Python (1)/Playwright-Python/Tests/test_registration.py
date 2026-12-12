import pytest
from playwright.sync_api import expect


@pytest.mark.order(4)
def test_registration(page, base_url):

    print("Opening Registration Page")

    page.goto(f"{base_url}/auth")

    print("Current URL:", page.url)
    print("Page Title:", page.title())

    print("Available input fields:")

    inputs = page.locator("input")

    for i in range(inputs.count()):
        field = inputs.nth(i)

        print(
            "Type:", field.get_attribute("type"),
            "Name:", field.get_attribute("name"),
            "ID:", field.get_attribute("id"),
            "Placeholder:", field.get_attribute("placeholder")
        )
