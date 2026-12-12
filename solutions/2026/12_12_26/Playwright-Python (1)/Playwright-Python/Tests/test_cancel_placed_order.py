import pytest
from playwright.sync_api import expect
from Pages.Order_Details import OrderDetails

@pytest.mark.order(21)
def test_cancel_placed_order(placed_order):

    print("\nStep 3: Cancel Order")

    order = OrderDetails(placed_order)

    order.cancel_order.click()
    placed_order.locator("#cancelOrderModal").wait_for(state="visible")

    placed_order.locator('textarea[name="cancellationReason"]').fill("Ordered by mistake")

    placed_order.get_by_role("button", name="Yes, Cancel Order").click()

    print("Order Cancelled")

    print("\nStep 4: Verify Cancelled Status")

    expect(placed_order.get_by_text("Cancelled", exact=True)).to_be_visible()

    print("Cancelled Status Verified")

    print("\n========== TEST COMPLETED ==========")
