import type { RequestHandler } from "express";

export const requireAuthentication: RequestHandler = (request, response, next) => {
  if (!request.session.customerName) {
    response.redirect("/login");
    return;
  }
  next();
};
