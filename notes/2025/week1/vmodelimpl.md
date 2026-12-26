# **Transflower Mentor Session**

# **Practical V-Model Implementation – From Business Requirement to Working Software**



TAP – Hands-on Engineering Lab

Day 4: Design + Development + Testing



**Today's objective:** Take one business requirement, understand it, design a solution, implement Python classes and verify the implementation using Pytest.

## **1. Let's begin with a business problem**

**Ravi Sir:**

"Good morning, students!

In our previous session, we understood the V-Model.

We learned that software development is not simply writing code.

First, we understand requirements. Then we design the solution, implement it and verify whether it satisfies the requirements.

Today, we are going to experience this entire journey.

Imagine Transflower Insurance approaches us with a business requirement.

They want to develop an application for managing insurance policies.

A customer should be able to purchase an insurance policy.

The application should calculate the premium and maintain policy information.

Our job is to build this small application.

But remember, we will not directly jump into Python coding.

We will follow the V-Model."

## **2. Step 1 – Requirements Analysis**

Left side of V – Requirements

### **Business scenario: Insurance Policy Management**

A customer visits Transflower Insurance and requests a life insurance policy.

The insurance agent collects customer information and policy details.

The application calculates the premium and creates a policy.

### **Functional requirements**

| Requirement ID | Business requirement               |
| -------------- | ---------------------------------- |
| FR001          | Register a customer                |
| FR002          | Create an insurance policy         |
| FR003          | Associate a policy with a customer |
| FR004          | Calculate policy premium           |
| FR005          | Display customer policy details    |

### **Business rules**

1. Customer must have a valid customer ID.
2. Customer name cannot be empty.
3. Policy coverage must be greater than zero.
4. Premium is calculated using the business-defined rate.
5. A policy must belong to a registered customer.

For our classroom exercise, we will use a simplified premium calculation of 2% of coverage. This is a teaching rule, not a real insurance pricing model.

**Ravi Sir:**

"Students, requirements are the foundation.

If you misunderstand the business requirement, you may develop technically perfect software that solves the wrong problem."

## **3. Step 2 – Use Case Design**

Who interacts with the system?

- Customer
- Insurance Agent
- Insurance Application

### **Use case diagram**

```
          TFL INSURANCE APPLICATION

 Customer                  Agent
    |                        |
    |                        |
    |       +-----------------------------+
    |       |                             |
    +------>| Register Customer           |
            |                             |
            | Create Insurance Policy <---+
            |                             |
    +------>| Purchase Policy             |
    |       |                             |
    |       | Calculate Premium           |
    |       |                             |
    +------>| View Policy Details         |
            |                             |
            +-----------------------------+
```

### **Use case description**

| Field            | Description                                                         |
| ---------------- | ------------------------------------------------------------------- |
| Use Case         | Purchase Insurance Policy                                           |
| Primary Actor    | Insurance Agent                                                     |
| Supporting Actor | Customer                                                            |
| Precondition     | Customer is registered                                              |
| Main Flow        | Select customer, select policy, calculate premium and create policy |
| Postcondition    | Policy details are stored                                           |
| Exception        | Invalid customer or invalid coverage                                |

## **4. Step 3 – System Design**

System Architecture

Now we identify the major components.

**TFLInsurance Application**

**Customer**

Management

**Policy**

Management

**Premium**

Calculation

**Policy**

Records

**Data Storage**

Customers and Policies

For today's exercise, we will implement the business logic in memory. Database integration will be our next engineering step.

## **5. Step 4 – High-Level Design**

Let's divide the application into modules.

```
TFLInsurance
     |
     |------ Customer Module
     |           |
     |           |--- Register Customer
     |           |--- View Customer
     |
     |------ Policy Module
     |           |
     |           |--- Create Policy
     |           |--- Calculate Premium
     |           |--- View Policy
     |
     |------ Insurance Service
                 |
                 |--- Purchase Policy
```

Each module has a responsibility.

This is an important software engineering principle:

**Separation of Concerns.**

## **6. Step 5 – Low-Level Design**

Now we identify classes and their relationships.

### **Class diagram**

```
+----------------------+
|       Customer       |
+----------------------+
| customer_id          |
| name                 |
| email                |
+----------------------+
| display_details()    |
+----------------------+
           |
           | 1
           |
           | owns
           |
           | *
+----------------------+
|    InsurancePolicy   |
+----------------------+
| policy_id            |
| policy_name          |
| coverage_amount      |
| premium              |
+----------------------+
| calculate_premium()  |
| display_details()    |
+----------------------+
```

### **Class responsibilities**

**Customer class**

Maintains customer information.

**InsurancePolicy class**

Maintains policy information and calculates premium.

**InsuranceService class**

Coordinates customer and policy operations.

## **7. Step 6 – Coding in Python**

Bottom of the V – Implementation

Now we are ready to write code.

Create this project structure:

```
TFLInsurance/
│
├── models/
│   ├── customer.py
│   └── insurance_policy.py
│
├── services/
│   └── insurance_service.py
│
├── tests/
│   ├── test_customer.py
│   └── test_policy.py
│
└── main.py
```

### **A. Customer class**

File: `models/customer.py`

```
class Customer:    def __init__(self, customer_id, name, email):        if customer_id <= 0:            raise ValueError("Invalid customer ID")        if not name.strip():            raise ValueError("Customer name is required")        self.customer_id = customer_id        self.name = name        self.email = email    def display_details(self):        print("Customer ID:", self.customer_id)        print("Name:", self.name)        print("Email:", self.email)
```

### **B. Insurance Policy class**

File: `models/insurance_policy.py`

```
class InsurancePolicy:    def __init__(        self,        policy_id,        policy_name,        coverage_amount    ):        if policy_id <= 0:            raise ValueError("Invalid policy ID")        if coverage_amount <= 0:            raise ValueError("Coverage must be positive")        self.policy_id = policy_id        self.policy_name = policy_name        self.coverage_amount = coverage_amount        self.premium = self.calculate_premium()    def calculate_premium(self):        return self.coverage_amount * 0.02    def display_details(self):        print("Policy ID:", self.policy_id)        print("Policy:", self.policy_name)        print("Coverage:", self.coverage_amount)        print("Premium:", self.premium)
```

### **C. Insurance Service class**

File: `services/insurance_service.py`

```
class InsuranceService:    def __init__(self):        self.customers = {}        self.policies = {}    def register_customer(self, customer):        if customer.customer_id in self.customers:            raise ValueError("Customer already exists")        self.customers[customer.customer_id] = customer    def purchase_policy(self, customer_id, policy):        if customer_id not in self.customers:            raise ValueError("Customer not registered")        if policy.policy_id in self.policies:            raise ValueError("Policy already exists")        self.policies[policy.policy_id] = {            "customer_id": customer_id,            "policy": policy        }        return policy
```

### **D. Main application**

File: `main.py`

```
from models.customer import Customerfrom models.insurance_policy import InsurancePolicyfrom services.insurance_service import InsuranceServiceservice = InsuranceService()customer = Customer(    101,    "Rahul",    "rahul@gmail.com")policy = InsurancePolicy(    501,    "Life Insurance",    100000)service.register_customer(customer)service.purchase_policy(101, policy)customer.display_details()policy.display_details()
```

Expected output:

```
Customer ID: 101
Name: Rahul
Email: rahul@gmail.com

Policy ID: 501
Policy: Life Insurance
Coverage: 100000
Premium: 2000.0
```

**Ravi Sir:**

"Observe something!

We started with a business requirement.

We converted it into use cases.

We identified modules.

We designed classes.

Finally, we implemented the business logic.

This is software engineering in action."

## **8. Step 7 – Unit Testing using Pytest**

Right side of V – Unit Testing

Now our responsibility changes.

We stop thinking about how to implement the method.

We start thinking about whether the method behaves correctly.

Install Pytest:

```
pip install pytest
```

File: `tests/test_policy.py`

```
import pytestfrom models.insurance_policy import InsurancePolicydef test_valid_policy():    policy = InsurancePolicy(        501,        "Life Insurance",        100000    )    assert policy.premium == 2000def test_invalid_coverage():    with pytest.raises(ValueError):        InsurancePolicy(            502,            "Life Insurance",            -1000        )def test_zero_coverage():    with pytest.raises(ValueError):        InsurancePolicy(            503,            "Life Insurance",            0        )
```

Execute:

```
pytest -v
```

Expected result:

```
test_valid_policy PASSED
test_invalid_coverage PASSED
test_zero_coverage PASSED

3 passed
```

### **Test customer registration**

File: `tests/test_customer.py`

```
import pytestfrom models.customer import Customerdef test_valid_customer():    customer = Customer(        101,        "Rahul",        "rahul@gmail.com"    )    assert customer.name == "Rahul"def test_invalid_customer_id():    with pytest.raises(ValueError):        Customer(            -1,            "Rahul",            "rahul@gmail.com"        )def test_empty_customer_name():    with pytest.raises(ValueError):        Customer(            102,            " ",            "rahul@gmail.com"        )
```

Execute:

```
pytest -v
```

Now we are testing the individual components.

This is Unit Testing.

## **9. Step 8 – Integration Testing**

Now we verify whether Customer, InsurancePolicy and InsuranceService work together.

Create:

`tests/test_integration.py`

```
from models.customer import Customerfrom models.insurance_policy import InsurancePolicyfrom services.insurance_service import InsuranceServicedef test_customer_purchase_policy():    service = InsuranceService()    customer = Customer(        101,        "Rahul",        "rahul@gmail.com"    )    policy = InsurancePolicy(        501,        "Life Insurance",        100000    )    service.register_customer(customer)    result = service.purchase_policy(        101,        policy    )    assert result.policy_id == 501    assert 501 in service.policies    assert service.policies[501]["customer_id"] == 101
```

What are we verifying?

- Customer registration.
- Policy creation.
- Customer-policy association.
- Service interaction.

This is Integration Testing.

## **10. Step 9 – System and Acceptance Testing**

Now we test the complete business journey.

```
Start Application
       |
       v
Register Customer
       |
       v
Create Insurance Policy
       |
       v
Purchase Policy
       |
       v
Calculate Premium
       |
       v
Display Policy Details
       |
       v
Verify Business Requirement
```

Our acceptance criteria:

| Requirement | Acceptance condition                    |
| ----------- | --------------------------------------- |
| FR001       | Customer can be registered              |
| FR002       | Policy can be created                   |
| FR003       | Registered customer can purchase policy |
| FR004       | Premium is calculated correctly         |
| FR005       | Policy information can be displayed     |

The business representative should verify that these requirements have been satisfied.

## **11. Complete V-Model mapping of our project**

| Development activity | Implementation artifact  | Testing counterpart |
| -------------------- | ------------------------ | ------------------- |
| Requirements         | Business requirements    | Acceptance Testing  |
| System Design        | Application architecture | System Testing      |
| HLD                  | Module structure         | Integration Testing |
| LLD                  | Classes and methods      | Unit Testing        |
| Coding               | Python implementation    | Test execution      |

## **What did we accomplish?**

- Converted business requirements into a software design.
- Created Python classes using OOP.
- Implemented business rules.
- Developed unit tests using Pytest.
- Verified interactions between application modules.
- Mapped implementation activities to the V-Model.

## **12. Student assignment – Extend TFLInsurance**

Now it is your turn.

Extend the application with the following requirements:

1. Add Employee class.
2. Add InsuranceAgent class.
3. Allow agents to sell insurance policies.
4. Add HealthInsurance and MotorInsurance classes.
5. Demonstrate inheritance and polymorphism.
6. Add customer claim submission.
7. Add claim approval and rejection.
8. Write corresponding Pytest test cases.

**Challenge:** Identify which methods need unit tests and which business workflows require integration tests.

## **13. Mentor's closing message**

**Ravi Sir:**

"Students, today we did something important.

We did not start with Python.

We started with a business problem.

We understood the requirement, designed a solution, developed classes, implemented business logic and verified our work.

This is the difference between learning a programming language and learning software engineering.

Remember:

A programming language teaches you syntax.

Object-oriented programming teaches you design.

Software engineering teaches you how to transform business problems into working solutions.

And quality assurance teaches you how to establish confidence in those solutions.

**Don't just become a person who writes code or executes test cases. Become an engineer who understands the complete software lifecycle.**"

# **Tap your potential.**

**Transflower Learning**

Understand → Design → Develop → Test → Deliver.

## **14. Knowledge assessment**

**TAP – V-Model Practical Assessment**

**1. Which activity comes first in our V-Model exercise?**

Coding

Requirements Analysis

Unit Testing



**2. Which class is responsible for customer information?**

Customer

InsuranceService

InsurancePolicy



**3. What does a unit test verify?**

The complete company workflow

An individual component or method

Only the user interface



**4. Which test verifies customer and policy service interactions?**

Integration Testing

Only acceptance testing

Usability Testing



**5. What is the primary objective of the V-Model?**

Write code without planning

Connect development activities with corresponding testing activities

Avoid testing

