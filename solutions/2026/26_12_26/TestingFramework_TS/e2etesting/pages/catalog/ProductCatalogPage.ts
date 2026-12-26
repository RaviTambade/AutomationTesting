import type { Page } from "@playwright/test";
import { BasePage } from "../BasePage";

export class ProductCatalogPage extends BasePage {
  constructor(page: Page) {
    super(page);
  }

  async addProduct(baseUrl: string, productId: string): Promise<void> {
    await this.navigate(`${baseUrl}/products`);
    await this.click(`#add-${productId}`);
  }
}
