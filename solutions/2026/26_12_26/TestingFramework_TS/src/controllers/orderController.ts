import type { RequestHandler } from "express";
import { sampleOrdersByCustomer } from "../models/orderModel";
import { renderOrderConfirmationPage, renderOrderHistoryPage } from "../views/orderViews";

export const orderHistory: RequestHandler = async (request, response) => {
  const customerName = request.session.customerName;
  if (!customerName) {
    response.redirect("/login");
    return;
  }

  const orders = [
    ...(sampleOrdersByCustomer[customerName] ?? []),
    ...(request.session.orders ?? []),
  ];
  response.send(await renderOrderHistoryPage(customerName, orders));
};

export const orderConfirmation: RequestHandler = async (request, response) => {
  const order = request.session.orders?.find((candidate) => candidate.id === request.params.orderId);
  if (!order) {
    response.redirect("/orders");
    return;
  }
  response.send(await renderOrderConfirmationPage(order));
};
