import type { Locator, Page } from "@playwright/test";
import { BasePage } from "../BasePage";

export class CheckoutPage extends BasePage {
  static readonly checkout = "#checkout";
  static readonly total = "#checkoutTotal";

  constructor(page: Page) {
    super(page);
  }

  async open(baseUrl: string): Promise<void> {
    await this.navigate(`${baseUrl}/checkout`);
  }

  async isLoaded(): Promise<void> {
    await this.expectVisible(CheckoutPage.checkout);
  }

  item(productId: string): Locator {
    return this.page.locator(`#checkout-item-${productId}`);
  }

  totalValue(): Locator {
    return this.page.locator(CheckoutPage.total);
  }
}
