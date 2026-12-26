# **Transflower Mentor Session**

# **Who is an Automation Tester?**



TAP – QA Learning Series

Day 2: Automation Testing Fundamentals



## **1. Let's continue our classroom journey**

**Ravi Sir:**

"Good morning, students! In our previous session, we learned about Manual Testing. We understood how a tester opens an application, enters data, clicks buttons, observes application behaviour and identifies defects. Today, let me ask you a question.

Suppose you are testing an e-commerce application.

Every day, you need to verify:

1. Customer registration.
2. Customer login.
3. Product search.
4. Add to cart.
5. Checkout.
6. Payment.
7. Order confirmation.

Imagine you have to execute these 100 test cases every day.

How much time will you need?

: Sir, probably several hours.

**Ravi Sir:**

Correct!

Now imagine you write a Python program that performs these activities automatically. You execute the program. The browser opens, enters credentials, searches products, adds products to the cart and verifies the order. You can repeat this process whenever required. Who is doing the testing now?

: Sir, the automation script!

**Ravi Sir:**

Exactly! This is the foundation of Automation Testing.

## **2. What is an Automation Tester?**

**Definition:**

An Automation Tester is a software quality professional who designs, develops and executes automated test scripts using programming languages and testing tools to verify application functionality.

In simple words:

**An Automation Tester teaches a computer how to perform testing activities automatically.**

[Playwright MCP for Automated Testing: Streamlining Reliable Test Automation](https://images.openai.com/static-rsc-4/ap12lJcL7tcQPHaFWzfy7hZ6DVgMleyw7NDncwsnhR8KH2yIAGzOM59WkxC6_svJmBQkDZJRVsyB_Ev81yXNzuZ5A04VOLbmPKBbZxh1nI4cCmf_JzqEjcPDozGNxf-Eli770bUwN3ALryyCaG-NjHt06LuD0_gD6qY4JqQYg5g?purpose=inline)

[synlabs.io](https://www.synlabs.io/post/playwright-mcp-for-automated-testing-streamlining-reliable-test-automation?utm_source=chatgpt.com)

Instead of manually repeating the same activities, the tester develops reusable automation scripts.

## **3. Understand the architecture of automation testing**

Let's understand how the different components work together.

## **Automation Testing Architecture**

**Automation Tester**

Designs test scenarios and scripts

**Python Programming**

Test logic and reusable classes

**Pytest**

Test execution and assertions

**Playwright**

Browser automation

**Web Application**

Transflower Retail Store

**Test Results and Reports**

Pass / Fail / Defect Evidence

Let's understand each component.

| Technology | Responsibility                |
| ---------- | ----------------------------- |
| Python     | Programming language          |
| Pytest     | Test execution framework      |
| Playwright | Browser automation library    |
| Browser    | Executes user interactions    |
| Assertions | Verify expected results       |
| Reports    | Communicate execution results |

## **4. Why should we learn Python?**

**Ravi Sir:**

"Students, automation testing is not just about learning a tool. You must learn programming fundamentals." Python helps us understand:

- Variables and data types.
- Conditions and loops.
- Functions.
- Classes and objects.
- Inheritance.
- Exception handling.
- Modules and packages.
- File handling.

These programming concepts help us develop reusable testing frameworks.

### **First Python automation example**

Let's write a simple Python program.

```
username = "ravi"password = "admin123"if username == "ravi" and password == "admin123":    print("Login Successful")else:    print("Invalid Credentials")
```

Output:

```
Login Successful
```

**Mentor explanation:**

This is not browser automation yet. We are learning how to represent the login business rule using programming logic. First understand the logic. Then automate the user interface.

## **5. What is Playwright?**

Playwright is a browser automation framework that allows developers and QA engineers to automate web applications.

It supports:

- Chromium
- Firefox
- WebKit

[Playwright Testing Tutorial for Beginners: Install and Run Your First Test - Upbeat Geek](https://images.openai.com/static-rsc-4/ctouyEQwq3W6imAJt9Sg-q5Gj-UklpjmQUwh9TYfaOgocw66FSJzXeui9Xekbknf4f2EbvC6uUtdh6j8kawAinfPplLvy3LWbW0c5Uks7XoCSNqJaBcKJW50ECjb5kiLq7l1epAJ8Btw7pfZej7oTwRa6LzT6akgzaWZM1RS6TM?purpose=inline)

[Best Practices | Playwright](https://images.openai.com/static-rsc-4/s95mNAqYWqokJFioj16G2-8OzqOla9hgbEWoXWIv2fFVwvwbl4KPPvQBwJRYeykyjbHQfiUKKBxeIg3DkY2IibvNCPETRUhCId0d-AsGndJ1oXwuSzNuwbwA7QJCm3MiNoqIZnp3Nj9G_WBbj87LrWcddK6xajeHCYepfgnf_t0?purpose=inline)

[Top 10 Test Automation Frameworks for JavaScript Developers (2025 Edition) - DEV Community](https://images.openai.com/static-rsc-4/kgqeBwrfQwBteTHsET0dfvQuhwu70DckUwu1JT2zo48bO5us1C6Hh0iORhQJTwPu06HXIMyqiuiFduNC1AVacKUQ_7llM5LgqVIEyxWIW4c8vp4smRlZKSzUOFcniSNb8GSN3pt5zXIOAmmnj25rvuRtPyFCNA15bAbxUS9Mkb0?purpose=inline)

9

Imagine a human tester performing these actions:

```
Open Browser
    |
Navigate to Website
    |
Enter Username
    |
Enter Password
    |
Click Login
    |
Verify Dashboard
```

Playwright allows us to write code to perform these actions.

## **6. Our first Playwright automation program**

Let's build a simple browser automation program using Python.

### **Step 1: Install Python packages**

```
pip install pytest playwright
```

Install browser binaries:

```
playwright install
```

### **Step 2: Create project structure**

```
TransflowerAutomation
│
├── tests
│   └── test_login.py
│
├── pages
│   └── login_page.py
│
├── conftest.py
│
└── requirements.txt
```

### **Step 3: Write your first test**

File: `tests/test_login.py`

```
from playwright.sync_api import sync_playwrightdef test_open_website():    with sync_playwright() as p:        browser = p.chromium.launch(            headless=False        )        page = browser.new_page()        page.goto("https://example.com")        print(page.title())        assert page.title() == "Example Domain"        browser.close()
```

Run:

```
pytest -v -s
```

What happens?

1. Python starts Playwright.
2. Chromium browser opens.
3. Website loads.
4. Page title is retrieved.
5. Assertion verifies the expected title.
6. Browser closes.

Learning milestone

You have just written your first browser automation test!

## **7. Understanding the difference between Manual and Automation Testing**

| Manual Tester                | Automation Tester                             |
| ---------------------------- | --------------------------------------------- |
| Executes test manually       | Develops executable test scripts              |
| Uses browser directly        | Controls browser through code                 |
| Repeats activities manually  | Reuses automation scripts                     |
| Primarily focuses on testing | Combines testing and programming              |
| Identifies defects           | Identifies defects and automates verification |
| Documents test execution     | Produces automated execution reports          |

Important: Automation testing does not replace exploratory testing, usability evaluation or human judgment.

A good automation engineer knows when to automate and when human investigation is more valuable.

## **8. Practical TAP assignment**

Hands-on Lab – 01

**Problem Statement: Automate Customer Login**

Application: Transflower Retail Store.

Business requirement:

An existing customer should be able to log in using valid credentials.

Test scenarios:

| Test ID   | Scenario                      | Expected Result |
| --------- | ----------------------------- | --------------- |
| LOGIN_001 | Valid username and password   | Dashboard       |
| LOGIN_002 | Invalid password              | Error message   |
| LOGIN_003 | Empty username                | Validation      |
| LOGIN_004 | Empty password                | Validation      |
| LOGIN_005 | Unauthorized dashboard access | Access denied   |

Student tasks:

1. Install Python.
2. Install Playwright.
3. Install Pytest.
4. Launch Chromium.
5. Navigate to the application.
6. Identify username and password fields.
7. Enter credentials.
8. Click Login.
9. Verify dashboard visibility.
10. Generate test execution results.

## **9. Think like an Automation Framework Architect**

**Ravi Sir:**

"Students, suppose tomorrow your company asks you to automate three different dashboards."

- Student Dashboard
- Mentor Dashboard
- Admin Dashboard

Would you write three completely independent automation programs? Or would you create a common parent class called `Dashboard` and derive three child classes? This is where object-oriented programming becomes useful.

Our next practical design:

```
              Dashboard
                  |
        __________|__________
       |          |          |
       v          v          v
 Student       Mentor      Admin
 Dashboard     Dashboard   Dashboard
```

We can implement common operations in the parent class and role-specific operations in child classes. This is how programming fundamentals become useful in real automation framework development.

## **10. Knowledge check**

**Automation Testing – Quiz**

0 of 4 answered

**1. What is the responsibility of an Automation Tester?**

Only manually clicking buttons

Designing and executing automated tests

Only developing business applications



**2. Which language are we using in this TAP automation lab?**

Python

SQL

HTML



**3. What is Playwright used for?**

Database administration

Browser automation

Image editing



**4. What is the purpose of an assertion?**

To verify an expected condition

To open a browser

To install Python



Submit answers

## **11. Mentor's closing message**

**Ravi Sir:**

"Dear students,

Don't become tool-dependent testers.

Become programming-oriented quality engineers.

Learn Python because it teaches you programming.

Learn Pytest because it teaches you structured test execution.

Learn Playwright because it teaches you browser automation.

Learn OOP because it teaches you how to design reusable frameworks.

And learn AI because it can accelerate your engineering activities.

But never forget:

**A tool can execute a test. An engineer must understand why that test matters.**

Tap your potential!

**Transflower Learning – Learn. Apply. Automate. Grow.**
 