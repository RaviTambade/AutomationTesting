# Transflower Testing Framework

A runnable teaching project demonstrating an object-oriented browser automation framework for an e-commerce login scenario using Python, Pytest and Playwright.

## What is included

- A small Flask demo application with login, dashboard and logout routes.
- Page Object Model (`BasePage`, `LoginPage`, `DashboardPage`).
- Pytest fixtures for starting/stopping the demo server and creating page objects.
- Positive and negative login tests.
- Environment-based configuration and HTML report support.

Demo credentials:
- Email: `rahul@test.com`
- Password: `Test@123`

These credentials are for local demonstration only. Do not use them in a real application.

## 1. Prerequisites

- Python 3.10 or newer
- pip
- A supported OS (Windows, macOS or Linux)

## 2. Create and activate a virtual environment

### Windows PowerShell
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

### macOS / Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
```

## 3. Install dependencies and browser

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
playwright install chromium
```

## 4. Configure

Copy `.env.example` to `.env` and adjust values if needed. Defaults work locally.

## 5. Run the tests

The test fixture starts the demo Flask application automatically.

```bash
pytest
```

Run only the valid-login test:

```bash
pytest tests/authentication/test_login.py::test_TC_LOGIN_001_valid_login -v
```

Run with a visible browser:

```bash
pytest --headed
```

Run and create an HTML report:

```bash
pytest --html=reports/report.html --self-contained-html
```

## 6. Run the demo application manually (optional)

In one terminal:

```bash
python demo_app/app.py
```

Open `http://127.0.0.1:5000` in a browser. Sign in using the demo credentials. Stop the server with Ctrl+C.

## Framework design

```text
Test case
   |
   v
Page Object (LoginPage / DashboardPage)
   |
   v
BasePage (shared browser operations)
   |
   v
Playwright Page
   |
   v
Demo e-commerce application
```

- `tests/` contains business-oriented test scenarios and assertions.
- `pages/` contains UI locators and page actions.
- `core/` contains shared browser/page behavior.
- `config/` contains environment configuration.
- `demo_app/` is the sample application under test.
- `test_data/` contains demonstration test data.

## Important design notes

1. Tests use Pytest fixtures and dependency injection; they do not need to inherit from a custom test base class.
2. Page objects encapsulate locators and interactions. Assertions about business outcomes remain in the test layer where practical.
3. The demo app uses a simple in-memory demonstration account and Flask session. It is not production authentication.
4. In a real application, authenticate against the real backend, use secure password hashing, CSRF protections, HTTPS, rate limiting and proper session management.
5. The demo server fixture is intended for local learning. For larger suites, use a separately managed test environment or a dedicated server process.

## Suggested student extensions

- Add registration and forgot-password page objects.
- Add invalid-email and empty-field scenarios.
- Add product search and add-to-cart workflows.
- Add API setup/cleanup helpers and parametrized test data.
- Add CI execution using GitHub Actions.
