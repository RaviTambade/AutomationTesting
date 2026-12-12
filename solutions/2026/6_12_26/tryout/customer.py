
class Customer:
    def __init__(self,name, age,salary):
            self.name=name
            self.age=age
            self.salay=salary

    def display(self):
        print("Customer:", self.name)
        print("Age:", self.age)
        print("Salary:",self.salay)


customer1 = Customer("Sneha", 28,50000)
customer2 = Customer("Ankush", 29,60000)
customer3 = Customer("Rutuja", 26,67000)

customer1.display()
customer2.display()
customer3.display()
