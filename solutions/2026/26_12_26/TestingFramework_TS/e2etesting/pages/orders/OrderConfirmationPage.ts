import type { Locator, Page } from "@playwright/test";
import { BasePage } from "../BasePage";

export class OrderConfirmationPage extends BasePage {
  static readonly confirmation = "#orderConfirmation";

  constructor(page: Page) {
    super(page);
  }

  async isLoaded(): Promise<void> {
    await this.expectVisible(OrderConfirmationPage.confirmation);
  }

  orderId(): Promise<string> {
    return this.page.locator("#orderId").innerText();
  }

  paymentStatus(): Locator {
    return this.page.locator("#paymentStatus");
  }

  orderTotal(): Locator {
    return this.page.locator("#orderTotal");
  }

  orderItems(): Locator {
    return this.page.locator("#orderItems");
  }
}
