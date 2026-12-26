import { randomUUID } from "node:crypto";
import type { RequestHandler } from "express";
import { createPaidOrder } from "../models/orderModel";
import { isPaymentApproved } from "../models/paymentModel";
import { cartTotal, getCartItems } from "../models/productModel";
import { renderCheckoutPage } from "../views/checkoutViews";

export const checkout: RequestHandler = async (request, response) => {
  const items = getCartItems(request.session.cart);
  if (items.length === 0) {
    response.redirect("/cart");
    return;
  }

  request.session.checkoutId = randomUUID();
  request.session.checkoutCartSignature = JSON.stringify(request.session.cart ?? {});
  const error = request.query.paymentError === "declined"
    ? "Payment was declined. Please try again."
    : null;
  response.send(await renderCheckoutPage(request.session.cart, request.session.checkoutId, error));
};

export const processPayment: RequestHandler = async (request, response) => {
  const checkoutId = String(request.body.checkoutId ?? "");
  const paymentToken = String(request.body.paymentToken ?? "");
  const existingOrderId = request.session.processedPayments?.[checkoutId];
  if (existingOrderId) {
    response.redirect(`/orders/confirmation/${existingOrderId}`);
    return;
  }

  const cart = request.session.cart;
  const items = getCartItems(cart);
  if (items.length === 0) {
    response.redirect("/cart");
    return;
  }

  if (
    !checkoutId ||
    checkoutId !== request.session.checkoutId ||
    JSON.stringify(cart ?? {}) !== request.session.checkoutCartSignature
  ) {
    request.session.checkoutId = randomUUID();
    request.session.checkoutCartSignature = JSON.stringify(cart ?? {});
    response.status(409).send(await renderCheckoutPage(
      cart,
      request.session.checkoutId,
      "Checkout changed. Review your order and submit payment again.",
    ));
    return;
  }

  if (!isPaymentApproved(paymentToken)) {
    response.redirect("/checkout?paymentError=declined");
    return;
  }

  if (!request.session.customerName) {
    response.redirect("/login");
    return;
  }

  const order = createPaidOrder(items, cartTotal(items));
  request.session.orders = [...(request.session.orders ?? []), order];
  request.session.processedPayments = {
    ...(request.session.processedPayments ?? {}),
    [checkoutId]: order.id,
  };
  request.session.cart = {};

  response.redirect(`/orders/confirmation/${order.id}`);
};
