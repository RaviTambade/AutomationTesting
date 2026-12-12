
namespace PortalApp.Models;

public class CartItem
{
    public int ProductId { get; set; }
    public string Title { get; set; } = string.Empty;
    public double UnitPrice { get; set; }
    public int Quantity { get; set; }
    public double Total => UnitPrice * Quantity;

    // Single Item Cancellation
    public bool IsCancelled { get; set; } = false;
    public string? CancellationReason { get; set; }
}
