import type { Order } from "../models/orderModel";
import { renderHtmlTemplate } from "./renderHtmlTemplate";

export const renderOrderHistoryPage = async (
  customerName: string,
  orders: Order[],
): Promise<string> => {
  const rows = await Promise.all(orders.map((order) => renderHtmlTemplate(
    "partials/order-row.html",
    {
      ORDER_ID: order.id,
      ORDER_DATE: order.date,
      ORDER_ITEMS: order.items,
      ORDER_TOTAL: order.total,
      ORDER_STATUS: order.status,
    },
  )));
  const content = orders.length
    ? await renderHtmlTemplate("partials/order-table.html", { ORDER_ROWS: rows.join("") }, ["ORDER_ROWS"])
    : await renderHtmlTemplate("partials/empty-orders.html", {});

  return renderHtmlTemplate("orders.html", {
    CUSTOMER_NAME: customerName,
    ORDER_CONTENT: content,
  }, ["ORDER_CONTENT"]);
};

export const renderOrderConfirmationPage = (order: Order): Promise<string> =>
  renderHtmlTemplate("order-confirmation.html", {
    ORDER_ID: order.id,
    PAYMENT_STATUS: order.status,
    ORDER_TOTAL: order.total,
    ORDER_ITEMS: order.items,
  });
