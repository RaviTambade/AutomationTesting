
using Microsoft.AspNetCore.Mvc;
using PortalApp.Models;
using PortalApp.Services;

namespace PortalApp.Controllers;

public class AuthController : Controller
{
    private readonly IRegisterServices _registerServices;

    public AuthController(IRegisterServices registerServices)
    {
        _registerServices = registerServices;
    }

    // Login Page
    [HttpGet]
    public IActionResult Login()
    {
        return View();
    }

    // Login Logic
    [HttpPost]
    public async Task<IActionResult> Login(
        LoginViewModel model,
        CancellationToken cancellationToken)
    {
        var user = await _registerServices.GetByUserNameAsync(
            model.Username, cancellationToken);

        if (user == null || user.password != model.Password)
        {
            ViewBag.Message = "Invalid username or password.";
            return View(model);
        }

        HttpContext.Session.SetString("CustomerName", user.username);

        return RedirectToAction("Index", "Dashboard");
    }

    // Register Page
    [HttpGet]
    public IActionResult Register()
    {
        return View();
    }

    // Register Logic
    [HttpPost]
    public async Task<IActionResult> Register(
        Register model,
        CancellationToken cancellationToken)
    {
        var registerExists = await _registerServices.GetByUserNameAsync(
            model.username, cancellationToken);

        if (registerExists != null)
        {
            ViewBag.Message = "Username already exists. Please choose another.";
            return View(model);
        }

        await _registerServices.CreateAsync(model, cancellationToken);

        return RedirectToAction(nameof(Login));
    }

    // Logout
    [HttpPost]
    public IActionResult Logout()
    {
        HttpContext.Session.Remove("CustomerName");
        return RedirectToAction(nameof(Login));
    }
}
