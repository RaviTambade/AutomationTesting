
using System.Text.Json;
using Microsoft.AspNetCore.Mvc;
using PortalApp.Models;
using System.IO;

namespace PortalApp.Controllers;

public class ShoppingCartController : Controller
{
    internal static readonly SemaphoreSlim FileLock = new(1, 1);

    private static readonly JsonSerializerOptions JsonOptions =
        new() { WriteIndented = true };

    public IActionResult Index()
    {
        var cart = GetCart();

        ViewBag.CartCount = cart.Sum(item => item.Quantity);

        return View(cart);
    }

    [HttpPost]
    public IActionResult AddToCart(int id, int quantity = 1)
    {
        if (quantity < 1)
        {
            TempData["CartMessage"] = "Quantity must be at least 1.";
            return RedirectToAction(nameof(Index));
        }

        var catalog = new Catalog();
        var product = catalog.products.FirstOrDefault(item => item.Id == id);

        if (product is null)
        {
            TempData["CartMessage"] = "Product not found.";
            return RedirectToAction(nameof(Index));
        }

        var cart = GetCart();
        var cartItem = cart.FirstOrDefault(item => item.ProductId == id);

        var desiredQuantity = cartItem is null
            ? quantity
            : cartItem.Quantity + quantity;

        if (desiredQuantity > product.Stock)
        {
            TempData["CartMessage"] =
                $"Only {product.Stock} units of {product.Title} are available.";

            return RedirectToAction(nameof(Index));
        }

        if (cartItem is null)
        {
            cart.Add(new CartItem
            {
                ProductId = product.Id,
                Title = product.Title,
                UnitPrice = product.UnitPrice,
                Quantity = quantity
            });
        }
        else
        {
            cartItem.Quantity = desiredQuantity;
        }

        SaveCart(cart);

        TempData["CartMessage"] = $"{product.Title} was added to the cart.";

        return RedirectToAction(nameof(Index));
    }

    [HttpPost]
    public IActionResult RemoveFromCart(int id)
    {
        var cart = GetCart();

        var cartItem = cart.FirstOrDefault(item => item.ProductId == id);

        if (cartItem is not null)
        {
            cart.Remove(cartItem);
            SaveCart(cart);

            TempData["CartMessage"] =
                $"{cartItem.Title} was removed from the cart.";
        }

        return RedirectToAction(nameof(Index));
    }

    [HttpPost]
    public IActionResult UpdateQuantity(int id, int quantity)
    {
        var cart = GetCart();

        var cartItem = cart.FirstOrDefault(item => item.ProductId == id);

        if (cartItem is null)
        {
            return RedirectToAction(nameof(Index));
        }

        if (quantity < 1)
        {
            cart.Remove(cartItem);
        }
        else
        {
            var product = new Catalog().products
                .FirstOrDefault(item => item.Id == id);

            if (product is null)
            {
                cart.Remove(cartItem);
            }
            else if (quantity > product.Stock)
            {
                TempData["CartMessage"] =
                    $"Only {product.Stock} units of {product.Title} are available.";

                return RedirectToAction(nameof(Index));
            }
            else
            {
                cartItem.Quantity = quantity;
            }
        }

        SaveCart(cart);

        return RedirectToAction(nameof(Index));
    }

    [HttpPost]
    public IActionResult Clear()
    {
        SaveCart(new List<CartItem>());

        TempData["CartMessage"] = "The cart was cleared.";

        return RedirectToAction(nameof(Index));
    }

    [HttpPost]
    public IActionResult Add(int id, int quantity = 1)
        => AddToCart(id, quantity);

    [HttpPost]
    public IActionResult Remove(int id)
        => RemoveFromCart(id);

    private List<CartItem> GetCart()
    {
        FileLock.Wait();

        try
        {
            var customerCarts = ReadCustomerCarts();
            var customerName = GetCustomerName();

            return customerCarts
                .FirstOrDefault(cart => cart.CustomerName == customerName)?
                .Items ?? new List<CartItem>();
        }
        finally
        {
            FileLock.Release();
        }
    }

    private void SaveCart(List<CartItem> cart)
    {
        FileLock.Wait();

        try
        {
            var customerCarts = ReadCustomerCarts();
            var customerName = GetCustomerName();

            var customerCart = customerCarts
                .FirstOrDefault(item => item.CustomerName == customerName);

            if (customerCart is null)
            {
                customerCarts.Add(new CustomerCart
                {
                    CustomerName = customerName,
                    Items = cart
                });
            }
            else
            {
                customerCart.Items = cart;
            }

            if (cart.Count == 0)
            {
                customerCarts.RemoveAll(
                    item => item.CustomerName == customerName);
            }

            System.IO.File.WriteAllText(
                GetCartFilePath(),
                JsonSerializer.Serialize(customerCarts, JsonOptions));
        }
        finally
        {
            FileLock.Release();
        }
    }

    private List<CustomerCart> ReadCustomerCarts()
    {
        var filePath = GetCartFilePath();

        if (!System.IO.File.Exists(filePath))
        {
            WriteEmptyCartFile(filePath);
            return new List<CustomerCart>();
        }

        try
        {
            var json = System.IO.File.ReadAllText(filePath);

            return string.IsNullOrWhiteSpace(json)
                ? new List<CustomerCart>()
                : JsonSerializer.Deserialize<List<CustomerCart>>(json)
                    ?? new List<CustomerCart>();
        }
        catch (JsonException)
        {
            WriteEmptyCartFile(filePath);
            return new List<CustomerCart>();
        }
    }

    private string GetCartFilePath()
    {
        var environment = HttpContext.RequestServices
            .GetRequiredService<IWebHostEnvironment>();

        return Path.Combine(environment.ContentRootPath, "cart.json");
    }

    private static void WriteEmptyCartFile(string filePath)
    {
        System.IO.File.WriteAllText(filePath, "[]");
    }

    private string GetCustomerName()
    {
        var customerName = HttpContext.Session.GetString("CustomerName");

        return string.IsNullOrWhiteSpace(customerName)
            ? "Guest"
            : customerName;
    }
}
