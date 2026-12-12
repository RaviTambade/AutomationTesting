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

\#chatgpt-mermaid-\_r_vr\_{font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";font-size:16px;fill:rgb(13, 13, 13);}@keyframes edge-animation-frame{from{stroke-dashoffset:0;}}@keyframes dash{to{stroke-dashoffset:0;}}#chatgpt-mermaid-\_r_vr\_ .edge-animation-slow{stroke-dasharray:9,5!important;stroke-dashoffset:900;animation:dash 50s linear infinite;stroke-linecap:round;}#chatgpt-mermaid-\_r_vr\_ .edge-animation-fast{stroke-dasharray:9,5!important;stroke-dashoffset:900;animation:dash 20s linear infinite;stroke-linecap:round;}#chatgpt-mermaid-\_r_vr\_ .error-icon{fill:rgb(243, 243, 243);}#chatgpt-mermaid-\_r_vr\_ .error-text{fill:rgb(13, 13, 13);stroke:rgb(13, 13, 13);}#chatgpt-mermaid-\_r_vr\_ .edge-thickness-normal{stroke-width:1px;}#chatgpt-mermaid-\_r_vr\_ .edge-thickness-thick{stroke-width:3.5px;}#chatgpt-mermaid-\_r_vr\_ .edge-pattern-solid{stroke-dasharray:0;}#chatgpt-mermaid-\_r_vr\_ .edge-thickness-invisible{stroke-width:0;fill:none;}#chatgpt-mermaid-\_r_vr\_ .edge-pattern-dashed{stroke-dasharray:3;}#chatgpt-mermaid-\_r_vr\_ .edge-pattern-dotted{stroke-dasharray:2;}#chatgpt-mermaid-\_r_vr\_ .marker{fill:rgb(143, 143, 143);stroke:rgb(143, 143, 143);}#chatgpt-mermaid-\_r_vr\_ .marker.cross{stroke:rgb(143, 143, 143);}#chatgpt-mermaid-\_r_vr\_ svg{font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";font-size:16px;}#chatgpt-mermaid-\_r_vr\_ p{margin:0;}#chatgpt-mermaid-\_r_vr\_ g.classGroup text{fill:rgb(83, 154, 248);stroke:none;font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";font-size:10px;}#chatgpt-mermaid-\_r_vr\_ g.classGroup text .title{font-weight:bolder;}#chatgpt-mermaid-\_r_vr\_ .cluster-label text{fill:rgb(13, 13, 13);}#chatgpt-mermaid-\_r_vr\_ .cluster-label span{color:rgb(13, 13, 13);}#chatgpt-mermaid-\_r_vr\_ .cluster-label span p{background-color:transparent;}#chatgpt-mermaid-\_r_vr\_ .cluster rect{fill:rgb(243, 243, 243);stroke:rgba(0, 0, 0, 0.1);stroke-width:1px;}#chatgpt-mermaid-\_r_vr\_ .cluster text{fill:rgb(13, 13, 13);}#chatgpt-mermaid-\_r_vr\_ .cluster span{color:rgb(13, 13, 13);}#chatgpt-mermaid-\_r_vr\_ .nodeLabel,#chatgpt-mermaid-\_r_vr\_ .edgeLabel{color:rgb(13, 13, 13);}#chatgpt-mermaid-\_r_vr\_ .noteLabel .nodeLabel,#chatgpt-mermaid-\_r_vr\_ .noteLabel .edgeLabel{color:rgb(13, 13, 13);}#chatgpt-mermaid-\_r_vr\_ .edgeLabel .label rect{fill:rgb(222, 234, 251);}#chatgpt-mermaid-\_r_vr\_ .label text{fill:rgb(13, 13, 13);}#chatgpt-mermaid-\_r_vr\_ .labelBkg{background:rgb(222, 234, 251);}#chatgpt-mermaid-\_r_vr\_ .edgeLabel .label span{background:rgb(222, 234, 251);}#chatgpt-mermaid-\_r_vr\_ .classTitle{font-weight:bolder;}#chatgpt-mermaid-\_r_vr\_ .node rect,#chatgpt-mermaid-\_r_vr\_ .node circle,#chatgpt-mermaid-\_r_vr\_ .node ellipse,#chatgpt-mermaid-\_r_vr\_ .node polygon,#chatgpt-mermaid-\_r_vr\_ .node path{fill:rgb(222, 234, 251);stroke:rgb(83, 154, 248);stroke-width:1;}#chatgpt-mermaid-\_r_vr\_ .divider{stroke:rgb(83, 154, 248);stroke-width:1;}#chatgpt-mermaid-\_r_vr\_ g.clickable{cursor:pointer;}#chatgpt-mermaid-\_r_vr\_ g.classGroup rect{fill:rgb(222, 234, 251);stroke:rgb(83, 154, 248);}#chatgpt-mermaid-\_r_vr\_ g.classGroup line{stroke:rgb(83, 154, 248);stroke-width:1;}#chatgpt-mermaid-\_r_vr\_ .classLabel .box{stroke:none;stroke-width:0;fill:rgb(222, 234, 251);opacity:0.5;}#chatgpt-mermaid-\_r_vr\_ .classLabel .label{fill:rgb(83, 154, 248);font-size:10px;}#chatgpt-mermaid-\_r_vr\_ .relation{stroke:rgb(143, 143, 143);stroke-width:1;fill:none;}#chatgpt-mermaid-\_r_vr\_ .dashed-line{stroke-dasharray:3;}#chatgpt-mermaid-\_r_vr\_ .dotted-line{stroke-dasharray:1 2;}#chatgpt-mermaid-\_r_vr\_ [id$="-compositionStart"],#chatgpt-mermaid-\_r_vr\_ .composition{fill:rgb(143, 143, 143)!important;stroke:rgb(143, 143, 143)!important;stroke-width:1;}#chatgpt-mermaid-\_r_vr\_ [id$="-compositionEnd"],#chatgpt-mermaid-\_r_vr\_ .composition{fill:rgb(143, 143, 143)!important;stroke:rgb(143, 143, 143)!important;stroke-width:1;}#chatgpt-mermaid-\_r_vr\_ [id$="-dependencyStart"],#chatgpt-mermaid-\_r_vr\_ .dependency{fill:rgb(143, 143, 143)!important;stroke:rgb(143, 143, 143)!important;stroke-width:1;}#chatgpt-mermaid-\_r_vr\_ [id$="-dependencyEnd"],#chatgpt-mermaid-\_r_vr\_ .dependency{fill:rgb(143, 143, 143)!important;stroke:rgb(143, 143, 143)!important;stroke-width:1;}#chatgpt-mermaid-\_r_vr\_ [id$="-extensionStart"],#chatgpt-mermaid-\_r_vr\_ .extension{fill:transparent!important;stroke:rgb(143, 143, 143)!important;stroke-width:1;}#chatgpt-mermaid-\_r_vr\_ [id$="-extensionEnd"],#chatgpt-mermaid-\_r_vr\_ .extension{fill:transparent!important;stroke:rgb(143, 143, 143)!important;stroke-width:1;}#chatgpt-mermaid-\_r_vr\_ [id$="-aggregationStart"],#chatgpt-mermaid-\_r_vr\_ .aggregation{fill:transparent!important;stroke:rgb(143, 143, 143)!important;stroke-width:1;}#chatgpt-mermaid-\_r_vr\_ [id$="-aggregationEnd"],#chatgpt-mermaid-\_r_vr\_ .aggregation{fill:transparent!important;stroke:rgb(143, 143, 143)!important;stroke-width:1;}#chatgpt-mermaid-\_r_vr\_ [id$="-lollipopStart"],#chatgpt-mermaid-\_r_vr\_ .lollipop{fill:rgb(222, 234, 251)!important;stroke:rgb(143, 143, 143)!important;stroke-width:1;}#chatgpt-mermaid-\_r_vr\_ [id$="-lollipopEnd"],#chatgpt-mermaid-\_r_vr\_ .lollipop{fill:rgb(222, 234, 251)!important;stroke:rgb(143, 143, 143)!important;stroke-width:1;}#chatgpt-mermaid-\_r_vr\_ .edgeTerminals{font-size:11px;line-height:initial;}#chatgpt-mermaid-\_r_vr\_ .classTitleText{text-anchor:middle;font-size:18px;fill:rgb(13, 13, 13);}#chatgpt-mermaid-\_r_vr\_ .edgeLabel[data-look="neo"]{background-color:rgb(252, 252, 252);text-align:center;}#chatgpt-mermaid-\_r_vr\_ .edgeLabel[data-look="neo"] p{background-color:rgb(252, 252, 252);}#chatgpt-mermaid-\_r_vr\_ .edgeLabel[data-look="neo"] rect{opacity:0.5;background-color:rgb(252, 252, 252);fill:rgb(252, 252, 252);}#chatgpt-mermaid-\_r_vr\_ .label-icon{display:inline-block;height:1em;overflow:visible;vertical-align:-0.125em;}#chatgpt-mermaid-\_r_vr\_ .node .label-icon path{fill:currentColor;stroke:revert;stroke-width:revert;}#chatgpt-mermaid-\_r_vr\_ .node .neo-node{stroke:rgb(83, 154, 248);}#chatgpt-mermaid-\_r_vr\_ [data-look="neo"].node rect,#chatgpt-mermaid-\_r_vr\_ [data-look="neo"].cluster rect,#chatgpt-mermaid-\_r_vr\_ [data-look="neo"].node polygon{stroke:url(#chatgpt-mermaid-\_r_vr\_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-\_r_vr\_ [data-look="neo"].swimlane.cluster rect{filter:none;}#chatgpt-mermaid-\_r_vr\_ [data-look="neo"].node path{stroke:url(#chatgpt-mermaid-\_r_vr\_-gradient);stroke-width:1px;}#chatgpt-mermaid-\_r_vr\_ [data-look="neo"].node .outer-path{filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-\_r_vr\_ [data-look="neo"].node .neo-line path{stroke:rgb(83, 154, 248);filter:none;}#chatgpt-mermaid-\_r_vr\_ [data-look="neo"].node circle{stroke:url(#chatgpt-mermaid-\_r_vr\_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-\_r_vr\_ [data-look="neo"].node circle .state-start{fill:#000000;}#chatgpt-mermaid-\_r_vr\_ [data-look="neo"].icon-shape .icon{fill:url(#chatgpt-mermaid-\_r_vr\_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-\_r_vr\_ [data-look="neo"].icon-shape .icon-neo path{stroke:url(#chatgpt-mermaid-\_r_vr\_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-\_r_vr\_ :root{--mermaid-font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";}BasePage+page+navigate(url)+click(locator)+fill(locator, value)LoginPage+email+password+login_button+login(email, password)ProductPage+search_product(name)+select_product()CartPage+add_product()+remove_product()+get_total()Header+search()+open_cart()+logout()

## **4. Implement the core framework**

Let's implement the important classes one by one.

### **A. core/base_page.py**

This is the parent class for all page classes.

```
from playwright.sync_api import Page, expectclass BasePage:    def __init__(self, page: Page):        self.page = page    def navigate(self, url: str):        self.page.goto(url)    def click(self, locator: str):        self.page.locator(locator).click()    def enter_text(self, locator: str, value: str):        self.page.locator(locator).fill(value)    def verify_visible(self, locator: str):        expect(self.page.locator(locator)).to_be_visible()    def get_title(self) -> str:        return self.page.title()    def take_screenshot(self, path: str):        self.page.screenshot(path=path)
```

**Mentor explanation:** We are avoiding duplicate browser interaction code in every page class.

### **B. pages/authentication/login_page.py**

LoginPage inherits BasePage.

```
from core.base_page import BasePageclass LoginPage(BasePage):    def __init__(self, page):        super().__init__(page)        self.email = "#email"        self.password = "#password"        self.login_button = "#loginButton"        self.error_message = "#errorMessage"    def open(self):        self.navigate("/Account/Login")    def enter_email(self, email: str):        self.enter_text(self.email, email)    def enter_password(self, password: str):        self.enter_text(self.password, password)    def click_login(self):        self.click(self.login_button)    def login(self, email: str, password: str):        self.enter_email(email)        self.enter_password(password)        self.click_login()
```

Notice that LoginPage does not implement browser launching. It receives an existing Playwright `Page` object.

### **C. pages/components/header.py**

Reusable UI components can also be implemented using classes.

```
from playwright.sync_api import Pageclass Header:    def __init__(self, page: Page):        self.page = page        self.search_box = "#searchBox"        self.cart_icon = "#cartIcon"        self.logout_button = "#logoutButton"    def search(self, product_name: str):        self.page.locator(self.search_box).fill(product_name)    def open_cart(self):        self.page.locator(self.cart_icon).click()    def logout(self):        self.page.locator(self.logout_button).click()
```

### **D. tests/conftest.py**

Pytest fixtures manage browser and test setup.

We use the `page` fixture provided by `pytest-playwright`.

```
import pytestfrom pages.authentication.login_page import LoginPage@pytest.fixturedef base_url():    return "http://localhost:8000"@pytest.fixturedef login_page(page, base_url):    login = LoginPage(page)    page.goto(base_url + "/Account/Login")    return login
```

The fixture creates the LoginPage object and makes it available to test functions.

### **E. tests/authentication/test_login.py**

Now look at how simple the actual test becomes.

```
from playwright.sync_api import expectdef test_TC_LOGIN_001_valid_login(login_page):    # Arrange    email = "rahul@test.com"    password = "Test@123"    # Act    login_page.login(email, password)    # Assert    expect(login_page.page).to_have_url(        "http://localhost:8000/Dashboard"    )    expect(        login_page.page.locator("#dashboard")    ).to_be_visible()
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

```
import osfrom dotenv import load_dotenvload_dotenv()BASE_URL = os.getenv(    "BASE_URL",    "http://localhost:8000")BROWSER = os.getenv("BROWSER", "chromium")HEADLESS = os.getenv("HEADLESS", "true").lower() == "true"TIMEOUT = 10000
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

[QA and Software Testing Services Experts | Ensure Flawless Software](https://images.openai.com/static-rsc-4/VLjNTGGDJEdl9E-qcldu149OeQs0dGlUq_44RkpA4pm0B48I9NfTvWSvDJT3lDQyCnyBMvxqbE99z4GWblzLM3JM1fvYdueXCyPlhR5LZo2P66mjmN7yf6B9SUOlKay5fXpkR7zoEH6_jWYj0uVkoIa6t-RyyTCAHX_Tbnd1y8g?purpose=inline)

[appsierra.com](https://appsierra.com/blog/qa-and-software-testing-services-experts?utm_source=chatgpt.com)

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

"Do not teach students to automate test cases. Teach them to engineer an automation framework."

That shift takes a student from being a script writer to becoming a Test Automation Engineer.