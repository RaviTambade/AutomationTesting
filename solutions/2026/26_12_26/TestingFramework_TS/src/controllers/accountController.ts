import type { RequestHandler } from "express";
import { cartItemCount } from "../models/productModel";
import { renderDashboardPage } from "../views/accountViews";

export const dashboard: RequestHandler = async (request, response) => {
  const customerName = request.session.customerName;
  if (!customerName) {
    response.redirect("/login");
    return;
  }

  response.send(await renderDashboardPage(
    customerName,
    cartItemCount(request.session.cart),
  ));
};
