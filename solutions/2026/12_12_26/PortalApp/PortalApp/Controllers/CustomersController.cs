using Microsoft.AspNetCore.Mvc;
using PortalApp.Models;

namespace PortalApp.Controllers;

public class CustomersController : Controller
{
    public IActionResult Index(string? search)
    {
        var customers = new CustomerDirectory().GetAllCustomers();

        if (!string.IsNullOrWhiteSpace(search))
        {
            customers = customers
                .Where(customer =>
                    customer.FirstName.Contains(search, StringComparison.OrdinalIgnoreCase) ||
                    customer.LastName.Contains(search, StringComparison.OrdinalIgnoreCase) ||
                    customer.Company.Contains(search, StringComparison.OrdinalIgnoreCase) ||
                    customer.Email.Contains(search, StringComparison.OrdinalIgnoreCase))
                .ToList();
        }

        ViewData["Search"] = search;
        return View(customers);
    }

    public IActionResult Details(int id)
    {
        var customer = new CustomerDirectory()
            .GetAllCustomers()
            .FirstOrDefault(item => item.Id == id);

        return customer is null ? NotFound() : View(customer);
    }
}
