
using Microsoft.AspNetCore.Mvc;
using PortalApp.Models;

namespace PortalApp.Controllers;

public class ProductsController : Controller
{
    public IActionResult Index(string? search)
    {
        var theCatalog = new Catalog();

        var products = theCatalog.products;

        if (!string.IsNullOrWhiteSpace(search))
        {
            products = products
                .Where(item =>
                    item.Title.Contains(
                        search,
                        StringComparison.OrdinalIgnoreCase
                    ))
                .ToList();
        }

        ViewBag.Search = search;

        return View(products);
    }

    public IActionResult Details(int id)
    {
        var theCatalog = new Catalog();

        var product = theCatalog.products
            .FirstOrDefault(item => item.Id == id);

        if (product is null)
        {
            return NotFound();
        }

        return View(product);
    }

    [HttpGet]
    public IActionResult Catalog()
    {
        var theCatalog = new Catalog();
        return Json(theCatalog.products);
    }
}
