import type { Locator, Page } from "@playwright/test";
import { BasePage } from "../BasePage";

export class CartPage extends BasePage {
  static readonly shoppingCart = "#shoppingCart";
  static readonly itemCount = "#cartItemCount";
  static readonly total = "#cartTotal";
  static readonly emptyCart = "#emptyCart";

  constructor(page: Page) {
    super(page);
  }

  async open(baseUrl: string): Promise<void> {
    await this.navigate(`${baseUrl}/cart`);
  }

  async isLoaded(): Promise<void> {
    await this.expectVisible(CartPage.shoppingCart);
  }

  item(productId: string): Locator {
    return this.page.locator(`#cart-item-${productId}`);
  }

  itemCountValue(): Locator {
    return this.page.locator(CartPage.itemCount);
  }

  totalValue(): Locator {
    return this.page.locator(CartPage.total);
  }

  emptyCartMessage(): Locator {
    return this.page.locator(CartPage.emptyCart);
  }

  async removeProduct(productName: string): Promise<void> {
    await this.page.getByRole("button", { name: `Remove ${productName}` }).click();
  }
}
