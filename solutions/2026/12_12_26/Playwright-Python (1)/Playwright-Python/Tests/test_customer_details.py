import pytest
from playwright.sync_api import Page, expect


@pytest.mark.order(20)
def test_customer_details(page: Page, base_url: str) -> None:

    page.goto(f"{base_url}/Customers/Details/45")
    expect(page.get_by_role("heading", name="Anish Adak")).to_be_visible()
    expect(page.get_by_text("Northwind Traders")).to_be_visible()
    expect(page.get_by_text("Status")).to_be_visible()
    expect(page.get_by_text("Email")).to_be_visible()
    expect(page.get_by_text("Phone")).to_be_visible()
    expect(page.get_by_text("Relationship notes")).to_be_visible()
    expect(page.get_by_role("link", name="Back to Customers")).to_be_visible()