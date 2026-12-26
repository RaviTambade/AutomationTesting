# Transflower Testing Framework

A runnable teaching project demonstrating an object-oriented browser automation framework for an e-commerce login scenario using TypeScript, Playwright Test and Node.js.

## Included

- An Express demo application with login, dashboard and logout routes.
- Page Object Model (`BasePage`, `LoginPage`, `DashboardPage`).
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

Copy `.env.example` to `.env` and adjust values if needed.

## Run tests

```powershell
npm.cmd test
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
