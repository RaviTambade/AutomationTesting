import type { Locator, Page } from "@playwright/test";
import { BasePage } from "../BasePage";

export class PaymentPage extends BasePage {
  static readonly paymentForm = "#paymentToken";
  static readonly paymentError = "#paymentError";

  constructor(page: Page) {
    super(page);
  }

  async isLoaded(): Promise<void> {
    await this.expectVisible(PaymentPage.paymentForm);
  }

  checkoutId(): Promise<string> {
    return this.page.locator("#checkoutId").inputValue();
  }

  paymentErrorMessage(): Locator {
    return this.page.locator(PaymentPage.paymentError);
  }

  async payWithToken(token: string): Promise<void> {
    await this.page.locator(PaymentPage.paymentForm).selectOption(token);
    await this.click("#payButton");
  }
}
