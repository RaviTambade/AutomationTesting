import { cartItemCount, formatPrice, products } from "../models/productModel";
import { renderHtmlTemplate } from "./renderHtmlTemplate";

export const renderProductCatalogPage = async (
  cart: Record<string, number> | undefined,
): Promise<string> => {
  const productCards = await Promise.all(products.map((product) => renderHtmlTemplate(
    "partials/product-card.html",
    {
      PRODUCT_ID: product.id,
      PRODUCT_NAME: product.name,
      PRODUCT_PRICE: formatPrice(product.price),
    },
  )));

  return renderHtmlTemplate("products.html", {
    CART_COUNT: cartItemCount(cart),
    PRODUCT_CARDS: productCards.join(""),
  }, ["PRODUCT_CARDS"]);
};
