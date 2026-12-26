import type { Locator, Page } from "@playwright/test";
import { BasePage } from "../BasePage";

export class OrdersPage extends BasePage {
  
  static readonly orders = "#orders";
  static readonly customerName = "#customerName";
  static readonly emptyOrders = "#emptyOrders";

  constructor(page: Page) {
    super(page);
  }

  async open(baseUrl: string): Promise<void> {
    await this.navigate(`${baseUrl}/orders`);
  }

  async isLoaded(): Promise<void> {
    await this.expectVisible(OrdersPage.orders);
  }

  async customerNameText(): Promise<string> {
    return this.page.locator(OrdersPage.customerName).innerText();
  }

  orderRow(orderId: string): Locator {
    return this.page.getByRole("row").filter({ hasText: orderId });
  }

  orderRows(): Locator {
    return this.page.getByRole("table").getByRole("row");
  }

  emptyOrdersMessage(): Locator {
    return this.page.locator(OrdersPage.emptyOrders);
  }
}
