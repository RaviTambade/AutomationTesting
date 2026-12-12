namespace PortalApp.Models;
public class Catalog
{ 
    public List<Product> products=new List<Product>();

    public Catalog()
    {
        this.products.Add(new Product
        {
            Id = 12,
            Title = "Gerbera",
            Description = "A bright decorative Gerbera flower.",
            UnitPrice = 4,
            Stock = 99
        });
        this.products.Add(new Product
        {
            Id = 13,
            Title = "Rose",
            Description = "A fresh long-stemmed rose.",
            UnitPrice = 5,
            Stock = 66
        });

         this.products.Add(new Product
        {
            Id = 14,
            Title = "Jasmine",
            Description = "A Slient Fregrance flower.",
            UnitPrice =1,
            Stock = 4399
        });
        this.products.Add(new Product
        {
            Id = 15,
            Title = "Lily",
            Description = "A delicate Lily.",
            UnitPrice = 5,
            Stock = 656
        });
    }

    
    //Indexer

    public Product this[int index]{
        get{return products[index];}
        set{ products[index]=value;}
    }

}