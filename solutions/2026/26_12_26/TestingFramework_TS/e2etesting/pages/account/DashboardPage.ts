import type { Locator, Page } from "@playwright/test";
import { BasePage } from "../BasePage";

export class DashboardPage extends BasePage {
  static readonly dashboard = "#dashboard";
  static readonly customerName = "#customerName";
  static readonly logoutButton = "#logoutButton";

  constructor(page: Page) {
    super(page);
  }

  async isLoaded(): Promise<void> {
    await this.expectVisible(DashboardPage.dashboard);
  }

  async open(baseUrl: string): Promise<void> {
    await this.navigate(`${baseUrl}/dashboard`);
  }

  async customerNameText(): Promise<string> {
    return this.page.locator(DashboardPage.customerName).innerText();
  }

  cartItemCount(): Locator {
    return this.page.locator("#cartItemCount");
  }

  async logout(): Promise<void> {
    await this.click(DashboardPage.logoutButton);
  }
}
