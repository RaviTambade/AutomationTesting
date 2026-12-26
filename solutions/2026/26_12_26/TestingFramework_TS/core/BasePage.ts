import { mkdir } from "node:fs/promises";
import { dirname } from "node:path";
import type { Page } from "@playwright/test";

export class BasePage {
  constructor(protected readonly page: Page) {}

  async navigate(url: string): Promise<void> {
    await this.page.goto(url);
  }

  async click(selector: string): Promise<void> {
    await this.page.locator(selector).click();
  }

  async fill(selector: string, value: string): Promise<void> {
    await this.page.locator(selector).fill(value);
  }

  async expectVisible(selector: string): Promise<void> {
    const { expect } = await import("@playwright/test");
    await expect(this.page.locator(selector)).toBeVisible();
  }

  async screenshot(path: string): Promise<void> {
    await mkdir(dirname(path), { recursive: true });
    await this.page.screenshot({ path, fullPage: true });
  }
}
