import { test, expect, type Page } from "@playwright/test";
import { settings } from "../../config/settings";
import { LoginPage } from "../../pages/authentication/LoginPage";
import { DashboardPage } from "../../pages/account/DashboardPage";

test.describe("authentication", () => {
  
  async function openLogin(page: Page): Promise<LoginPage> {
    const loginPage = new LoginPage(page);
    await loginPage.open(settings.baseUrl);
    return loginPage;
  }

  test("TC_LOGIN_001 valid login", async ({ page }) => {

    test.info().annotations.push({ type: "tag", description: "smoke" });

    const loginPage = await openLogin(page);
    await loginPage.login(settings.testEmail, settings.testPassword);

    await expect(page).toHaveURL(`${settings.baseUrl}/dashboard`);
    const dashboard = new DashboardPage(page);
    await dashboard.isLoaded();
    await expect(dashboard.customerNameText()).resolves.toBe("Rahul");
  });

  test("TC_LOGIN_002 invalid password shows error", async ({ page }) => {
    test.info().annotations.push({ type: "tag", description: "regression" });
    const loginPage = await openLogin(page);
    await loginPage.login(settings.testEmail, "WrongPassword123");

    await expect(page.locator(LoginPage.errorMessage)).toBeVisible();
    await expect(page.locator(LoginPage.errorMessage)).toContainText("Invalid email or password");
    await expect(page).toHaveURL(`${settings.baseUrl}/login`);
  });

  test("TC_LOGIN_003 dashboard requires authentication", async ({ page }) => {
    test.info().annotations.push({ type: "tag", description: "regression" });
    await page.goto(`${settings.baseUrl}/dashboard`);
    await expect(page).toHaveURL(`${settings.baseUrl}/login`);
  });
});
