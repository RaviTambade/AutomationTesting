# Transflower Testing Framework

A runnable teaching project demonstrating an object-oriented browser automation framework for an e-commerce login scenario using TypeScript, Playwright Test and Node.js.

## Included

- An Express demo application with authentication, product catalog, shopping cart, checkout, payment and order-history routes.
- Application source under `src/`, organized into Express routes, controllers, models, middleware, and HTML views in `src/public/`.
- Static CSS and public assets served through Express static middleware; controllers populate HTML templates with session data.
- End-to-end tests, page objects, test data, test cases, and Playwright configuration under `e2etesting/`.
- Page Object Model (`e2etesting/pages/BasePage.ts`, `LoginPage`, `DashboardPage`).
- Playwright web-server setup for the demo application.
- Positive and negative login tests.
- Environment-based configuration and HTML reporting.

Demo credentials:
- Email: `rahul@test.com`
- Password: `Test@123`

## Prerequisites

- Node.js 20 or newer
- npm

## Install

```powershell
npm.cmd install
npx.cmd playwright install chromium
```

## Configure

Copy `e2etesting/.env.example` to `e2etesting/.env` and adjust values if needed.

## Run tests

```powershell
npm.cmd test
```

Type-check the application and test code:

```powershell
npm.cmd run typecheck
```

Run with a visible browser:

```powershell
npm.cmd run test:headed
```

Run the smoke test:

```powershell
npm.cmd run test:smoke
```

Run and create an HTML report:

```powershell
npm.cmd run test:report
```

## Run the demo application manually

```powershell
npm.cmd run demo
```

Open `http://127.0.0.1:5000/login`.
