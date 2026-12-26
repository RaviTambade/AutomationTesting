import { test, expect } from "@playwright/test";
import { settings } from "../../config/settings";
import { LoginPage } from "../../pages/authentication/LoginPage";
import { OrdersPage } from "../../pages/orders/OrdersPage";

test.describe("order history", () => {
  test("signed-in customer can view their orders", async ({ page }) => {
    const loginPage = new LoginPage(page);
    await loginPage.open(settings.baseUrl);
    await loginPage.login(settings.testEmail, settings.testPassword);

    const ordersPage = new OrdersPage(page);
    await ordersPage.open(settings.baseUrl);
    await ordersPage.isLoaded();

    await expect(page).toHaveURL(`${settings.baseUrl}/orders`);
    await expect(page.getByRole("heading", { name: "Order History" })).toBeVisible();
    expect(await ordersPage.customerNameText()).toBe("Rahul");
    await expect(ordersPage.orderRow("ORD-1001")).toContainText("Wireless Headphones");
    await expect(ordersPage.orderRow("ORD-1001")).toContainText("Delivered");
    await expect(ordersPage.orderRow("ORD-1002")).toContainText("Bluetooth Speaker");
    await expect(ordersPage.orderRow("ORD-1002")).toContainText("Shipped");
  });

  test("order history requires authentication", async ({ page }) => {
    const ordersPage = new OrdersPage(page);
    await ordersPage.open(settings.baseUrl);

    await expect(page).toHaveURL(`${settings.baseUrl}/login`);
  });
});
