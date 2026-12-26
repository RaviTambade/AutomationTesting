import { test, expect } from "@playwright/test";
import { settings } from "../../config/settings";
import { DashboardPage } from "../../pages/account/DashboardPage";
import { LoginPage } from "../../pages/authentication/LoginPage";
import { CartPage } from "../../pages/cart/CartPage";
import { ProductCatalogPage } from "../../pages/catalog/ProductCatalogPage";
import cartSample from "../../TestData/cartsample.json";

test.describe("shopping cart", () => {
  test.beforeEach(async ({ page }) => {
    const loginPage = new LoginPage(page);
    await loginPage.open(settings.baseUrl);
    await loginPage.login(settings.testEmail, settings.testPassword);
  });

  test("TC_CART_001 customer can add a product to the cart", async ({ page }) => {
    const catalogPage = new ProductCatalogPage(page);
    const cartPage = new CartPage(page);
    const product = cartSample.products.wirelessHeadphones;
    await catalogPage.addProduct(settings.baseUrl, product.id);
    await cartPage.isLoaded();

    await expect(page).toHaveURL(`${settings.baseUrl}/cart`);
    await expect(cartPage.itemCountValue()).toHaveText(cartSample.expected.singleProductCount);
    await expect(cartPage.item(product.id)).toContainText(product.name);
    await expect(cartPage.item(product.id)).toContainText(product.unitPrice);
    await expect(cartPage.totalValue()).toHaveText(cartSample.expected.singleProductTotal);

    const dashboardPage = new DashboardPage(page);
    await dashboardPage.open(settings.baseUrl);
    await expect(dashboardPage.cartItemCount()).toHaveText("1");
  });

  test("TC_CART_002 customer can remove one product and keep others", async ({ page }) => {
    const catalogPage = new ProductCatalogPage(page);
    const cartPage = new CartPage(page);
    const { wirelessHeadphones, bluetoothSpeaker } = cartSample.products;
    await catalogPage.addProduct(settings.baseUrl, wirelessHeadphones.id);
    await catalogPage.addProduct(settings.baseUrl, bluetoothSpeaker.id);

    await cartPage.removeProduct(wirelessHeadphones.name);

    await expect(cartPage.item(wirelessHeadphones.id)).toHaveCount(0);
    await expect(cartPage.item(bluetoothSpeaker.id)).toContainText(bluetoothSpeaker.name);
    await expect(cartPage.itemCountValue()).toHaveText(cartSample.expected.afterRemovalCount);
    await expect(cartPage.totalValue()).toHaveText(cartSample.expected.afterRemovalTotal);
  });

  test("TC_CART_003 customer can view all cart products and the calculated total", async ({ page }) => {
    const catalogPage = new ProductCatalogPage(page);
    const cartPage = new CartPage(page);
    const products = Object.values(cartSample.products);
    for (const product of products) {
      await catalogPage.addProduct(settings.baseUrl, product.id);
    }
    await cartPage.isLoaded();

    for (const product of products) {
      const item = cartPage.item(product.id);
      await expect(item).toContainText(product.name);
      await expect(item).toContainText(product.unitPrice);
      await expect(item.getByRole("cell").nth(2)).toHaveText(String(product.quantity));
    }
    await expect(cartPage.itemCountValue()).toHaveText(cartSample.expected.allProductsCount);
    await expect(cartPage.totalValue()).toHaveText(cartSample.expected.allProductsTotal);
  });
});
