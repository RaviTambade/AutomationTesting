import { cartTotal, formatPrice, getCartItems } from "../models/productModel";
import { renderHtmlTemplate } from "./renderHtmlTemplate";

export const renderCheckoutPage = async (
  cart: Record<string, number> | undefined,
  checkoutId: string,
  error: string | null = null,
): Promise<string> => {
  const items = getCartItems(cart);
  const total = cartTotal(items);
  const rows = await Promise.all(items.map((item) => renderHtmlTemplate(
    "partials/checkout-row.html",
    {
      PRODUCT_ID: item.id,
      PRODUCT_NAME: item.name,
      UNIT_PRICE: formatPrice(item.price),
      QUANTITY: item.quantity,
      LINE_TOTAL: formatPrice(item.price * item.quantity),
    },
  )));

  return renderHtmlTemplate("checkout.html", {
    ERROR_HIDDEN: error ? "" : "hidden",
    PAYMENT_ERROR: error ?? "",
    CHECKOUT_ROWS: rows.join(""),
    ORDER_TOTAL: formatPrice(total),
    CHECKOUT_ID: checkoutId,
  }, ["CHECKOUT_ROWS"]);
};
