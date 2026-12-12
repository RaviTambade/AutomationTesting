import pytest
from playwright.sync_api import expect

@pytest.mark.order(17)
def test_my_orders(placed_order):

    print("\nStep 3: Open My Orders")

    placed_order.get_by_role("link", name="My Orders").last.click()

    print("My Orders Page Opened")

    print("\nStep 4: Verify My Orders")

    expect(placed_order.get_by_role("heading", name="My Orders")).to_be_visible()

    print("My Orders Heading Verified")

    print("\n========== TEST COMPLETED ==========")
