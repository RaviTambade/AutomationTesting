import pytest
from playwright.sync_api import Page, expect


@pytest.mark.order(6)
def test_product_search(page: Page, base_url: str):

    print("\nStep 1: Open Products Page")

    page.goto(f"{base_url}/Products")

    expect(
        page.get_by_role("heading", name="Products available for Sale")
    ).to_be_visible()

    print("\nStep 2: Search Gerbera")

    search = page.get_by_placeholder("Search products")

    search.fill("Gerbera")

    page.get_by_role("button", name="Search").click()

    print("\nStep 3: Verify Search Result")

    expect(
        page.get_by_role("heading", name="Gerbera")
    ).to_be_visible()

    print("\nStep 4: Verify Search Value")

    expect(search).to_have_value("Gerbera")

    print("\nProduct Search Test Passed")
