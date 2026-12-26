# **Transflower Testing Framework**

## **Python + Pytest + Playwright – Object-Oriented Automation Architecture**

**Project:** Transflower Retail Store – E-Commerce Test Automation Framework

**Objective:** Build a reusable, maintainable, scalable browser automation framework using Python, Pytest and Playwright, following Object-Oriented Programming (OOP), Page Object Model (POM), reusable components and data-driven testing principles.

The idea is to teach TAP students to think like Software Test Automation Engineers rather than simply writing independent test scripts.

## **1. Proposed standard folder structure**

```

TransflowerTestingFramework/
│
├── config/
│   ├── __init__.py
│   ├── settings.py
│   ├── environments.py
│   └── browser_config.py
│
├── core/
│   ├── __init__.py
│   ├── base_page.py
│   ├── base_test.py
│   ├── driver_factory.py
│   ├── api_client.py
│   └── logger.py
│
├── pages/
│   ├── __init__.py
│   ├── base/
│   │   ├── __init__.py
│   │   └── common_page.py
│   │
│   ├── components/
│   │   ├── __init__.py
│   │   ├── header.py
│   │   ├── navigation.py
│   │   ├── product_card.py
│   │   ├── search_bar.py
│   │   └── shopping_cart.py
│   │
│   ├── authentication/
│   │   ├── __init__.py
│   │   ├── login_page.py
│   │   ├── registration_page.py
│   │   └── forgot_password_page.py
│   │
│   ├── catalog/
│   │   ├── __init__.py
│   │   ├── product_list_page.py
│   │   ├── product_details_page.py
│   │   └── search_results_page.py
│   │
│   ├── cart/
│   │   ├── __init__.py
│   │   └── cart_page.py
│   │
│   ├── checkout/
│   │   ├── __init__.py
│   │   ├── checkout_page.py
│   │   └── payment_page.py
│   │
│   ├── orders/
│   │   ├── __init__.py
│   │   ├── order_confirmation_page.py
│   │   └── order_history_page.py
│   │
│   └── account/
│       ├── __init__.py
│       └── profile_page.py
│
├── tests/
│   ├── conftest.py
│   │
│   ├── authentication/
│   │   ├── test_login.py
│   │   ├── test_registration.py
│   │   └── test_logout.py
│   │
│   ├── catalog/
│   │   ├── test_product_search.py
│   │   ├── test_product_details.py
│   │   └── test_product_filter.py
│   │
│   ├── cart/
│   │   ├── test_add_to_cart.py
│   │   ├── test_remove_from_cart.py
│   │   └── test_cart_calculation.py
│   │
│   ├── checkout/
│   │   ├── test_checkout.py
│   │   └── test_payment.py
│   │
│   ├── orders/
│   │   ├── test_order_confirmation.py
│   │   └── test_order_history.py
│   │
│   └── account/
│       └── test_profile.py
│
├── test_data/
│   ├── users.json
│   ├── products.json
│   ├── orders.json
│   └── invalid_credentials.json
│
├── utilities/
│   ├── __init__.py
│   ├── data_reader.py
│   ├── screenshot_manager.py
│   ├── waits.py
│   └── assertions.py
│
├── reports/
│   └── .gitkeep
│
├── logs/
│   └── .gitkeep
│
├── screenshots/
│   └── .gitkeep
│
├── .env.example
├── .gitignore
├── pytest.ini
├── requirements.txt
└── README.md

```

This structure separates the application pages, test scenarios, test infrastructure, data and reporting responsibilities.

## **2. Architectural layers and responsibilities**

Think of this framework as a software application itself. Every folder has a specific responsibility.

## **Transflower Testing Architecture**

**Test Layer**

Pytest test cases – Business scenarios

`tests/authentication/` · `tests/cart/` · `tests/checkout/`

**Page Object Layer**

Application pages and reusable UI components

`pages/authentication/` · `pages/components/`

**Core Framework Layer**

BasePage · Configuration · Logging · API Client

`core/`

**Automation Engine**

Pytest + Playwright + Browser

Chromium · Firefox · WebKit

| Folder        | Responsibility                    |
| ------------- | --------------------------------- |
| `config`      | Environment and browser settings  |
| `core`        | Reusable framework infrastructure |
| `pages`       | Page Object Model classes         |
| `tests`       | Actual test scenarios             |
| `test_data`   | Input and expected test data      |
| `utilities`   | Common helper functionality       |
| `reports`     | Test execution reports            |
| `logs`        | Execution logs                    |
| `screenshots` | Failure and evidence screenshots  |

## **3. Object-Oriented design – Class relationships**

We will use four important OOP principles.

**1. Inheritance**

Every application page inherits common browser operations from `BasePage`.

**2. Encapsulation**

Locators and page-specific operations are maintained inside their respective page classes.

**3. Abstraction**

The test case calls `login()` instead of knowing how to locate and interact with every HTML element.

**4. Composition**

A page can use reusable components such as Header, Navigation and ShoppingCart.

```
                  +-----------------------------+
                  |          BasePage           |
                  +-----------------------------+
                  | + page                      |
                  +-----------------------------+
                  | + navigate(url)             |
                  | + click(locator)            |
                  | + fill(locator, value)      |
                  +-----------------------------+
                              ^
                              |
              +---------------+----------------+
              |               |                |
              |               |                |
     +----------------+ +----------------+ +----------------+
     |   LoginPage    | |  ProductPage   | |    CartPage    |
     +----------------+ +----------------+ +----------------+
     | + email        | | + search       | | + add_product  |
     | + password     | |   _product     | | + remove       |
     | + login_button | | + select       | |   _product     |
     +----------------+ |   _product     | | + get_total    |
     | + login()      | +----------------+ +----------------+
     +----------------+


                  +-----------------------------+
                  |           Header            |
                  +-----------------------------+
                  | + search()                  |
                  | + open_cart()               |
                  | + logout()                  |
                  +-----------------------------+
```

## **4. Implement the core framework**

Let's implement the important classes one by one.

### **A. core/base_page.py**

This is the parent class for all page classes.

```python
from playwright.sync_api import Page, expect


class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def navigate(self, url: str):
        self.page.goto(url)

    def click(self, locator: str):
        self.page.locator(locator).click()

    def enter_text(self, locator: str, value: str):
        self.page.locator(locator).fill(value)

    def verify_visible(self, locator: str):
        expect(self.page.locator(locator)).to_be_visible()

    def get_title(self) -> str:
        return self.page.title()

    def take_screenshot(self, path: str):
        self.page.screenshot(path=path)
```

**Mentor explanation:** We are avoiding duplicate browser interaction code in every page class.

### **B. pages/authentication/login_page.py**

LoginPage inherits BasePage.

```python
from core.base_page import BasePage


class LoginPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.email = "#email"
        self.password = "#password"
        self.login_button = "#loginButton"
        self.error_message = "#errorMessage"

    def open(self):
        self.navigate("/Account/Login")

    def enter_email(self, email: str):
        self.enter_text(self.email, email)

    def enter_password(self, password: str):
        self.enter_text(self.password, password)

    def click_login(self):
        self.click(self.login_button)

    def login(self, email: str, password: str):
        self.enter_email(email)
        self.enter_password(password)
        self.click_login()
```

Notice that LoginPage does not implement browser launching. It receives an existing Playwright `Page` object.

### **C. pages/components/header.py**

Reusable UI components can also be implemented using classes.

```python
from playwright.sync_api import Page


class Header:
    def __init__(self, page: Page):
        self.page = page
        self.search_box = "#searchBox"
        self.cart_icon = "#cartIcon"
        self.logout_button = "#logoutButton"

    def search(self, product_name: str):
        self.page.locator(self.search_box).fill(product_name)

    def open_cart(self):
        self.page.locator(self.cart_icon).click()

    def logout(self):
        self.page.locator(self.logout_button).click()
```

### **D. tests/conftest.py**

Pytest fixtures manage browser and test setup.

We use the `page` fixture provided by `pytest-playwright`.

```python
import pytest

from pages.authentication.login_page import LoginPage


@pytest.fixture
def base_url():
    return "http://localhost:8000"


@pytest.fixture
def login_page(page, base_url):
    login = LoginPage(page)
    page.goto(base_url + "/Account/Login")
    return login
```

The fixture creates the LoginPage object and makes it available to test functions.

### **E. tests/authentication/test_login.py**

Now look at how simple the actual test becomes.

```python
from playwright.sync_api import expect


def test_TC_LOGIN_001_valid_login(login_page):
    # Arrange
    email = "rahul@test.com"
    password = "Test@123"

    # Act
    login_page.login(email, password)

    # Assert
    expect(login_page.page).to_have_url("http://localhost:8000/Dashboard")
    expect(login_page.page.locator("#dashboard")).to_be_visible()
```

This is the beauty of the Page Object Model.

The test describes business behavior. The page object handles browser interactions.

## **5. Configuration files**

### **requirements.txt**

```

pytest
pytest-playwright
playwright
pytest-html
python-dotenv
requests

```

### **pytest.ini**

```

[pytest]

testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts = -v --tb=short

markers =
    smoke: Smoke test cases
    regression: Regression test cases
    sanity: Sanity test cases
    authentication: Authentication tests
    checkout: Checkout tests

```

### **config/settings.py**

```python
import os

from dotenv import load_dotenv


load_dotenv()

BASE_URL = os.getenv("BASE_URL","http://localhost:8000",)
BROWSER = os.getenv("BROWSER", "chromium")
HEADLESS = os.getenv("HEADLESS", "true").lower() == "true"
TIMEOUT = 10000
```

## **6. Test execution strategy**

We should organize tests according to business capabilities.

| Test suite        | Sample test cases                     |
| ----------------- | ------------------------------------- |
| Authentication    | Login, registration, logout           |
| Product Catalogue | Search, filter, product details       |
| Shopping Cart     | Add, remove, quantity, total          |
| Checkout          | Address, shipping, payment            |
| Order Management  | Order creation, confirmation, history |
| Customer Account  | Profile, password, account details    |

Run individual test:

```
pytest tests/authentication/test_login.py -v
```

Run smoke tests:

```
pytest -m smoke
```

Run regression tests:

```
pytest -m regression
```

Run with visible browser:

```
pytest --headed
```

Run with HTML report:

```
pytest --html=reports/report.html --self-contained-html
```

Run using Chromium:

```
pytest --browser chromium
```

Run using multiple browsers:

```
pytest --browser chromium --browser firefox --browser webkit
```

## **7. Recommended design principles for Transflower**

| Principle           | Implementation                                  |
| ------------------- | ----------------------------------------------- |
| SRP                 | Each page class has one primary responsibility  |
| OCP                 | Add new page classes without modifying BasePage |
| Reusability         | Common operations reside in BasePage            |
| Encapsulation       | Locators stay inside page classes               |
| Abstraction         | Test cases call business-level methods          |
| DRY                 | Avoid repeating browser interaction code        |
| Data-driven testing | Use JSON/CSV/pytest parametrization             |
| Maintainability     | Keep selectors and workflows organized          |

One important architectural decision: use Pytest fixtures for test lifecycle management rather than forcing every test function into a custom inheritance hierarchy. OOP belongs primarily in the framework's page objects, components and service classes.

## **8. Suggested implementation roadmap for TAP students**

## **Transflower Testing Framework – 6 Sprints**

1. **Sprint 1 – Automation Fundamentals**

   Python OOP, Pytest, Playwright, browser, DOM and locators.

   Deliverable

   First automated login test.
2. **Sprint 2 – Framework Foundation**

   Folder structure, BasePage, configuration, fixtures and logging.

   Deliverable

   Reusable automation framework.
3. **Sprint 3 – Page Object Model**

   LoginPage, RegistrationPage, ProductPage, CartPage.

   Deliverable

   Object-oriented page repository.
4. **Sprint 4 – E-Commerce Business Testing**

   Product search, shopping cart, checkout and order management.

   Deliverable

   End-to-end customer journey tests.
5. **Sprint 5 – Advanced Automation**

   Data-driven testing, API testing, parallel execution, browser compatibility and reporting.

   Deliverable

   Regression automation suite.
6. **Sprint 6 – CI/CD and Quality Engineering**

   Git, GitHub Actions, test reports, defect tracking and execution pipelines.

   Deliverable

   Automated testing pipeline.

## **9. Final engineering vision**

The objective is not to create 100 independent Python scripts.

The objective is to build a reusable Testing Framework that can test different e-commerce applications by changing configuration, test data and page implementations.

**Think like a framework developer:**

```
Test Case
    |
    v
Page Object
    |
    v
Reusable Components
    |
    v
Base Page
    |
    v
Playwright Browser Engine
    |
    v
E-Commerce Application
    |
    v
Test Evidence + Reports
```

**Transflower Mentor's message:**

"Do not just learn to automate test cases. Learn to engineer an automation framework."

That shift takes a student from being a script writer to becoming a Test Automation Engineer.