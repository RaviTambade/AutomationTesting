import type { RequestHandler } from "express";
import { findProduct } from "../models/productModel";
import { renderShoppingCartPage } from "../views/cartViews";

export const shoppingCart: RequestHandler = async (request, response) => {
  response.send(await renderShoppingCartPage(request.session.cart));
};

export const addProduct: RequestHandler = (request, response) => {
  const productId = request.params.productId;
  if (Array.isArray(productId)) {
    response.sendStatus(404);
    return;
  }
  const product = findProduct(productId);
  if (!product) {
    response.sendStatus(404);
    return;
  }

  const cart = request.session.cart ?? {};
  cart[product.id] = (cart[product.id] ?? 0) + 1;
  request.session.cart = cart;
  response.redirect("/cart");
};

export const removeProduct: RequestHandler = (request, response) => {
  const productId = request.params.productId;
  if (Array.isArray(productId)) {
    response.sendStatus(404);
    return;
  }
  const product = findProduct(productId);
  if (!product) {
    response.sendStatus(404);
    return;
  }

  if (request.session.cart) {
    delete request.session.cart[product.id];
  }
  response.redirect("/cart");
};
