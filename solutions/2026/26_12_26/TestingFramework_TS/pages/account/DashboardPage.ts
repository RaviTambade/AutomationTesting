import type { Page } from "@playwright/test";
import { BasePage } from "../../core/BasePage";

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

  async customerNameText(): Promise<string> {
    return this.page.locator(DashboardPage.customerName).innerText();
  }

  async logout(): Promise<void> {
    await this.click(DashboardPage.logoutButton);
  }
}
