import pytest
from playwright.sync_api import expect
from Pages.Order_Details import OrderDetails

@pytest.mark.order(22)
def test_cancel_order_with_reason(placed_order):

    print("\nStep 3: Cancel Order With Reason")

    order = OrderDetails(placed_order)
    reason = "Ordered by mistake"

    order.cancel_order.click()
    placed_order.locator("#cancelOrderModal").wait_for(state="visible")

    placed_order.locator('textarea[name="cancellationReason"]').fill(reason)
    placed_order.get_by_role("button", name="Yes, Cancel Order").click()

    print("Order Cancelled With Reason")

    print("\nStep 4: Verify Cancellation Reason")

    expect(placed_order.locator("p").filter(has_text=reason)).to_be_visible()

    print("Cancellation Reason Verified")

    print("\n========== TEST COMPLETED ==========")
