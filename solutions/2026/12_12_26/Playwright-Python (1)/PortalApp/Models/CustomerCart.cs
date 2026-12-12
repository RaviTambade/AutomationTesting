namespace PortalApp.Models;

public class CustomerCart
{
    public string CustomerName { get; set; } = "Guest";
    public List<CartItem> Items { get; set; } = new();
}
