import { cartItemCount, cartTotal, formatPrice, getCartItems } from "../models/productModel";
import { renderHtmlTemplate } from "./renderHtmlTemplate";

export const renderShoppingCartPage = async (
  cart: Record<string, number> | undefined,
): Promise<string> => {
  const items = getCartItems(cart);
  const total = cartTotal(items);
  const cartRows = await Promise.all(items.map((item) => renderHtmlTemplate(
    "partials/cart-row.html",
    {
      PRODUCT_ID: item.id,
      PRODUCT_NAME: item.name,
      UNIT_PRICE: formatPrice(item.price),
      QUANTITY: item.quantity,
      LINE_TOTAL: formatPrice(item.price * item.quantity),
    },
  )));
  const content = items.length
    ? await renderHtmlTemplate("partials/cart-table.html", { CART_ROWS: cartRows.join("") }, ["CART_ROWS"])
    : await renderHtmlTemplate("partials/empty-cart.html", {});
  const checkoutLink = items.length
    ? await renderHtmlTemplate("partials/checkout-link.html", {})
    : "";

  return renderHtmlTemplate("cart.html", {
    CART_COUNT: cartItemCount(cart),
    CART_TOTAL: formatPrice(total),
    CART_CONTENT: content,
    CHECKOUT_LINK: checkoutLink,
  }, ["CART_CONTENT", "CHECKOUT_LINK"]);
};
