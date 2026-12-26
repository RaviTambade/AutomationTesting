import type { Page } from "@playwright/test";
import { BasePage } from "../../core/BasePage";

export class LoginPage extends BasePage {
  static readonly email = "#email";
  static readonly password = "#password";
  static readonly loginButton = "#loginButton";
  static readonly errorMessage = "#errorMessage";

  constructor(page: Page) {
    super(page);
  }

  async open(baseUrl: string): Promise<void> {
    await this.navigate(`${baseUrl}/login`);
  }

  async login(email: string, password: string): Promise<void> {
    await this.fill(LoginPage.email, email);
    await this.fill(LoginPage.password, password);
    await this.click(LoginPage.loginButton);
  }

  get browserPage(): Page {
    return this.page;
  }
}
