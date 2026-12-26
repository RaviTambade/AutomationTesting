import { defineConfig, devices } from "@playwright/test";
import { settings } from "./config/settings";

export default defineConfig({
  testDir: "./tests",
  fullyParallel: false,
  workers: 1,
  reporter: [["list"], ["html", { outputFolder: "playwright-report", open: "never" }]],
  use: {
    baseURL: settings.baseUrl,
    headless: settings.headless,
    trace: "retain-on-failure",
  },
  projects: [
    { name: "chromium", use: { ...devices["Desktop Chrome"] } },
  ],
  webServer: {
    command: "npm.cmd run demo",
    url: settings.baseUrl,
    reuseExistingServer: true,
    timeout: 30_000,
  },
});
