namespace PortalApp.Models;

public class CustomerDirectory
{
    private readonly List<Customer> _customers =
    [
        new Customer
        {
            Id = 45,
            FirstName = "Anish",
            LastName = "Adak",
            Company = "Northwind Traders",
            Email = "anish.adak@example.com",
            Phone = "555-0101",
            Status = "Active",
            Notes = "Interested in the spring product range."
        },
        new Customer
        {
            Id = 32,
            FirstName = "Pranav",
            LastName = "Waghmode",
            Company = "Contoso Ltd.",
            Email = "pranav.waghmode@example.com",
            Phone = "555-0102",
            Status = "Lead",
            Notes = "Follow up about a potential first order."
        }
    ];

    public List<Customer> GetAllCustomers() => _customers;
}
