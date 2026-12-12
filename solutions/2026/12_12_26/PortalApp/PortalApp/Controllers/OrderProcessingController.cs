
using System.Text.Json;
using Microsoft.AspNetCore.Mvc;
using PortalApp.Models;

namespace PortalApp.Controllers;

public class OrderProcessingController : Controller
{
    private static readonly SemaphoreSlim FileLock =
        ShoppingCartController.FileLock;

    private static readonly JsonSerializerOptions JsonOptions =
        new() { WriteIndented = true };

    // Check whether customer is logged in
    private bool IsCustomerLoggedIn()
    {
        var customerName = HttpContext.Session.GetString("CustomerName");

        return !string.IsNullOrWhiteSpace(customerName);
    }

    // Display all orders of logged-in customer
    [HttpGet]
    public IActionResult Index()
    {
        if (!IsCustomerLoggedIn())
            return RedirectToAction("Login", "Auth");

        FileLock.Wait();

        try
        {
            var customerName = GetCustomerName();

            return View(ReadOrdersUnsafe()
                .Where(order => order.CustomerName == customerName)
                .OrderByDescending(order => order.PlacedAt)
                .ToList());
        }
        finally
        {
            FileLock.Release();
        }
    }

    // Display order details
    [HttpGet]
    public IActionResult Details(int id)
    {
        if (!IsCustomerLoggedIn())
            return RedirectToAction("Login", "Auth");

        FileLock.Wait();

        try
        {
            var order = ReadOrdersUnsafe().FirstOrDefault(item =>
                item.Id == id && item.CustomerName == GetCustomerName());

            return order is null ? NotFound() : View(order);
        }
        finally
        {
            FileLock.Release();
        }
    }

    // Place new order
    [HttpPost]
    public IActionResult Place()
    {
        if (!IsCustomerLoggedIn())
            return RedirectToAction("Login", "Auth");

        FileLock.Wait();

        try
        {
            var customerName = GetCustomerName();
            var cartFilePath = GetCartFilePath();

            var customerCarts =
                ReadJsonFile<List<CustomerCart>>(cartFilePath);

            var customerCart = customerCarts.FirstOrDefault(cart =>
                cart.CustomerName == customerName);

            if (customerCart is null || customerCart.Items.Count == 0)
            {
                TempData["OrderMessage"] =
                    "Your cart is empty. Add products before placing an order.";

                return RedirectToAction("Index", "ShoppingCart");
            }

            var orders = ReadOrdersUnsafe();

            var order = new CustomerOrder
            {
                Id = orders.Count == 0 ? 1 : orders.Max(item => item.Id) + 1,
                CustomerName = customerName,
                PlacedAt = DateTime.UtcNow,

                Items = customerCart.Items.Select(item => new CartItem
                {
                    ProductId = item.ProductId,
                    Title = item.Title,
                    UnitPrice = item.UnitPrice,
                    Quantity = item.Quantity
                }).ToList()
            };

            orders.Add(order);

            WriteJsonFile(GetOrdersFilePath(), orders);

            customerCarts.Remove(customerCart);

            WriteJsonFile(cartFilePath, customerCarts);

            TempData["OrderMessage"] =
                $"Order #{order.Id} was placed successfully.";

            return RedirectToAction(nameof(Details), new { id = order.Id });
        }
        finally
        {
            FileLock.Release();
        }
    }

    // Cancel order with reason and refund details
    [HttpPost]
    public IActionResult Cancel(int orderId, string cancellationReason)
    {
        if (!IsCustomerLoggedIn())
            return RedirectToAction("Login", "Auth");

        FileLock.Wait();

        try
        {
            var orders = ReadOrdersUnsafe();

            var order = orders.FirstOrDefault(item =>
                item.Id == orderId && item.CustomerName == GetCustomerName());

            if (order is null)
                return NotFound();

            if (order.Status != "Placed")
            {
                TempData["OrderMessage"] =
                    "This order cannot be cancelled.";

                return RedirectToAction(nameof(Details), new { id = orderId });
            }

            if (string.IsNullOrWhiteSpace(cancellationReason))
            {
                TempData["OrderMessage"] =
                    "Please enter cancellation reason.";

                return RedirectToAction(nameof(Details), new { id = orderId });
            }

            order.Status = "Cancelled";
            order.CancellationReason = cancellationReason.Trim();
            order.CancelledAt = DateTime.UtcNow;

            if (order.PaymentMethod == "Online")
            {
                order.RefundStatus = "Pending";
                order.RefundAmount = order.Total;
            }
            else
            {
                order.RefundStatus = "NotApplicable";
                order.RefundAmount = 0;
            }

            WriteJsonFile(GetOrdersFilePath(), orders);

            TempData["OrderMessage"] =
                $"Order #{order.Id} was cancelled.";

            return RedirectToAction(nameof(Details), new { id = orderId });
        }
        finally
        {
            FileLock.Release();
        }
    }

    // Read orders from JSON file
    private List<CustomerOrder> ReadOrdersUnsafe() =>
        ReadJsonFile<List<CustomerOrder>>(GetOrdersFilePath());

    private static T ReadJsonFile<T>(string filePath) where T : new()
    {
        if (!System.IO.File.Exists(filePath))
            return new T();

        var json = System.IO.File.ReadAllText(filePath);

        return string.IsNullOrWhiteSpace(json)
            ? new T()
            : JsonSerializer.Deserialize<T>(json) ?? new T();
    }

    // Write data to JSON file
    private static void WriteJsonFile<T>(string filePath, T value)
    {
        System.IO.File.WriteAllText(
            filePath,
            JsonSerializer.Serialize(value, JsonOptions));
    }

    private string GetCartFilePath() =>
        Path.Combine(GetEnvironment().ContentRootPath, "cart.json");

    private string GetOrdersFilePath() =>
        Path.Combine(GetEnvironment().ContentRootPath, "orders.json");

    private Microsoft.AspNetCore.Hosting.IWebHostEnvironment GetEnvironment() =>
        HttpContext.RequestServices.GetRequiredService
        <Microsoft.AspNetCore.Hosting.IWebHostEnvironment>();

    private string GetCustomerName()
    {
        var customerName = HttpContext.Session.GetString("CustomerName");

        return string.IsNullOrWhiteSpace(customerName)
            ? "Guest"
            : customerName;
    }
}
