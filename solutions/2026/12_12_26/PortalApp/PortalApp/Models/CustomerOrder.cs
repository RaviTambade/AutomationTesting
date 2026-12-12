
namespace PortalApp.Models;

public class CustomerOrder
{
    public int Id { get; set; }

    public string CustomerName { get; set; } = string.Empty;

    public DateTime PlacedAt { get; set; }

    public string Status { get; set; } = "Placed";

    public List<CartItem> Items { get; set; } = new();

    public double Total => Items.Sum(item => item.Total);

    // Cancellation Details
    public string? CancellationReason { get; set; }

    public DateTime? CancelledAt { get; set; }

    // Payment and Refund Details
    public string PaymentMethod { get; set; } = "CashOnDelivery";

    public string RefundStatus { get; set; } = "NotApplicable";

    public double RefundAmount { get; set; }
}
