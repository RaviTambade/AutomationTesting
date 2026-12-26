import { renderHtmlTemplate } from "./renderHtmlTemplate";

export const renderDashboardPage = (customerName: string, itemCount: number): Promise<string> =>
  renderHtmlTemplate("dashboard.html", {
    CUSTOMER_NAME: customerName,
    CART_COUNT: itemCount,
  });
