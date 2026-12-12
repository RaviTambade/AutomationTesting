namespace PortalApp.Models;

public class Product
{
    public int Id { get; set; }
    public string Title { get; set; } = string.Empty;
    public string Description { get; set; } = string.Empty;
    public double UnitPrice { get; set; }
    public int Stock { get; set; }
}