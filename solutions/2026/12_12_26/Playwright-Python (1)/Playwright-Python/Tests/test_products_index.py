import pytest
from playwright.sync_api import Page, expect

 
@pytest.mark.order(5)
def test_products_index_page_is_available(page: Page, base_url: str) -> None:

    page.goto(f"{base_url}/Products/Index")

    expect(page.get_by_role("heading", name="Products available for Sale")).to_be_visible()
    expect(page.get_by_role("link", name="View Cart")).to_be_visible()
    expect(page.get_by_role("link", name="My Orders").first).to_be_visible()
    expect(page.locator(".card").first).to_be_visible()
    expect(page.locator(".card-title").first).to_be_visible()
    expect(page.locator(".card-text").first).to_be_visible()
    expect(page.get_by_text("Price:").first).to_be_visible()
    expect(page.get_by_text("In stock:").first).to_be_visible()
    expect(page.get_by_role("link", name="Details").first).to_be_visible()
    expect(page.get_by_role("button", name="Add to Cart").first).to_be_enabled()