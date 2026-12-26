import type { RequestHandler } from "express";
import { renderProductCatalogPage } from "../views/catalogViews";

export const products: RequestHandler = async (request, response) => {
  response.send(await renderProductCatalogPage(request.session.cart));
};
