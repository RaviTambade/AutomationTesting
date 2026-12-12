
using PortalApp.Repositories;
using PortalApp.Services;

var builder = WebApplication.CreateBuilder(args);

// Add MVC services
builder.Services.AddControllersWithViews();

// Register Repository and Services
builder.Services.AddScoped<IRegisterRepository, RegisterRepositories>();
builder.Services.AddScoped<IRegisterServices, RegisterServices>();

// Session Configuration
builder.Services.AddDistributedMemoryCache();

builder.Services.AddSession(options =>
{
    options.IdleTimeout = TimeSpan.FromMinutes(30);
    options.Cookie.HttpOnly = true;
    options.Cookie.IsEssential = true;
});

var app = builder.Build();

// Configure HTTP request pipeline
if (!app.Environment.IsDevelopment())
{
    app.UseExceptionHandler("/Home/Error");
    app.UseHsts();
}

app.UseHttpsRedirection();

app.UseStaticFiles();

app.UseRouting();

// Session must be enabled before controllers access HttpContext.Session
app.UseSession();

app.UseAuthorization();

// Customers Route
app.MapControllerRoute(
    name: "customers",
    pattern: "customers/{action=Index}/{id?}",
    defaults: new { controller = "Customers" });

// Shopping Cart Route
app.MapControllerRoute(
    name: "shopping-cart",
    pattern: "shopping-cart/{action=Index}/{id?}",
    defaults: new { controller = "ShoppingCart" });

// Order Processing Route
app.MapControllerRoute(
    name: "order-processing",
    pattern: "orders/{action=Index}/{id?}",
    defaults: new { controller = "OrderProcessing" });

// Products Route
app.MapControllerRoute(
    name: "products",
    pattern: "products/{action=Index}/{id?}",
    defaults: new { controller = "Products" });

// Authentication Route
app.MapControllerRoute(
    name: "auth",
    pattern: "auth/{action=Login}/{id?}",
    defaults: new { controller = "Auth" });

// Default Route
app.MapControllerRoute(
    name: "default",
    pattern: "{controller=Home}/{action=Index}/{id?}")
    .WithStaticAssets();

app.Run();
