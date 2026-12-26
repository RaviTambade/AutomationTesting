import { test, expect, type Page } from "@playwright/test";
import { settings } from "../../config/settings";
import { LoginPage } from "../../pages/authentication/LoginPage";
import { CartPage } from "../../pages/cart/CartPage";
import { ProductCatalogPage } from "../../pages/catalog/ProductCatalogPage";
import { CheckoutPage } from "../../pages/checkout/CheckoutPage";
import { PaymentPage } from "../../pages/payment/PaymentPage";
import { OrderConfirmationPage } from "../../pages/orders/OrderConfirmationPage";
import { OrdersPage } from "../../pages/orders/OrdersPage";
import cartSample from "../../TestData/cartsample.json";

async function signIn(page: Page): Promise<void> {
  const loginPage = new LoginPage(page);
  await loginPage.open(settings.baseUrl);
  await loginPage.login(settings.testEmail, settings.testPassword);
}

test.describe("payment processing", () => {
  test.describe("authenticated customer", () => {
    test.beforeEach(async ({ page }) => {
      await signIn(page);
      const catalogPage = new ProductCatalogPage(page);
      await catalogPage.addProduct(
        settings.baseUrl,
        cartSample.products.wirelessHeadphones.id,
      );
    });

    test("TC_PAYMENT_001 successful payment places an order", async ({ page }) => {
      const product = cartSample.products.wirelessHeadphones;
      const checkoutPage = new CheckoutPage(page);
      await checkoutPage.open(settings.baseUrl);
      await checkoutPage.isLoaded();

      await expect(checkoutPage.item(product.id)).toContainText(product.name);
      await expect(checkoutPage.totalValue()).toHaveText(cartSample.expected.singleProductTotal);
      const paymentPage = new PaymentPage(page);
      await paymentPage.isLoaded();
      await paymentPage.payWithToken(cartSample.paymentTokens.success);

      const confirmationPage = new OrderConfirmationPage(page);
      await confirmationPage.isLoaded();
      await expect(page).toHaveURL(/\/orders\/confirmation\/ORD-/);
      await expect(confirmationPage.paymentStatus()).toHaveText("Paid");
      await expect(confirmationPage.orderTotal()).toHaveText(cartSample.expected.singleProductTotal);
      await expect(confirmationPage.orderItems()).toContainText(`${product.name} x 1`);
      const orderId = await confirmationPage.orderId();

      const ordersPage = new OrdersPage(page);
      await ordersPage.open(settings.baseUrl);
      await expect(ordersPage.orderRow(orderId)).toContainText("Paid");
      await expect(ordersPage.orderRow(orderId)).toContainText(product.name);

      const cartPage = new CartPage(page);
      await cartPage.open(settings.baseUrl);
      await expect(cartPage.emptyCartMessage()).toBeVisible();
    });

    test("TC_PAYMENT_002 declined payment preserves the cart and creates no order", async ({ page }) => {
      const ordersPage = new OrdersPage(page);
      await ordersPage.open(settings.baseUrl);
      const orderCountBeforePayment = await ordersPage.orderRows().count();

      const checkoutPage = new CheckoutPage(page);
      await checkoutPage.open(settings.baseUrl);
      const paymentPage = new PaymentPage(page);
      await paymentPage.payWithToken(cartSample.paymentTokens.declined);

      await expect(page).toHaveURL(`${settings.baseUrl}/checkout?paymentError=declined`);
      await expect(paymentPage.paymentErrorMessage()).toContainText("Payment was declined");

      const cartPage = new CartPage(page);
      await cartPage.open(settings.baseUrl);
      await expect(cartPage.item(cartSample.products.wirelessHeadphones.id)).toBeVisible();
      await expect(cartPage.itemCountValue()).toHaveText("1");

      await ordersPage.open(settings.baseUrl);
      await expect(ordersPage.orderRows()).toHaveCount(orderCountBeforePayment);
    });

    test("TC_PAYMENT_004 duplicate payment submission creates only one order", async ({ page }) => {
      const checkoutPage = new CheckoutPage(page);
      await checkoutPage.open(settings.baseUrl);
      const paymentPage = new PaymentPage(page);
      const checkoutId = await paymentPage.checkoutId();
      await paymentPage.payWithToken(cartSample.paymentTokens.success);

      const confirmationPage = new OrderConfirmationPage(page);
      const orderId = await confirmationPage.orderId();
      const replayResponse = await page.request.post(`${settings.baseUrl}/checkout/pay`, {
        form: {
          checkoutId,
          paymentToken: cartSample.paymentTokens.success,
        },
      });

      expect(replayResponse.ok()).toBe(true);
      expect(replayResponse.url()).toBe(`${settings.baseUrl}/orders/confirmation/${orderId}`);

      const ordersPage = new OrdersPage(page);
      await ordersPage.open(settings.baseUrl);
      await expect(ordersPage.orderRow(orderId)).toHaveCount(1);
    });
  });

  test("TC_PAYMENT_003 checkout requires authentication", async ({ page }) => {
    const checkoutPage = new CheckoutPage(page);
    await checkoutPage.open(settings.baseUrl);

    await expect(page).toHaveURL(`${settings.baseUrl}/login`);
  });
});
