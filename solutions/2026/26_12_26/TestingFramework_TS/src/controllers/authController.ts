import type { RequestHandler } from "express";
import { renderLoginPage } from "../views/authViews";

export const home: RequestHandler = (_request, response) => {
  response.redirect("/login");
};

export const loginPage: RequestHandler = async (_request, response) => {
  response.send(await renderLoginPage());
};

export const login: RequestHandler = async (request, response) => {
  const email = String(request.body.email ?? "");
  const password = String(request.body.password ?? "");

  if (email !== "rahul@test.com" || password !== "Test@123") {
    response.status(401).send(await renderLoginPage("Invalid email or password"));
    return;
  }

  request.session.customerName = "Rahul";
  response.redirect("/dashboard");
};

export const logout: RequestHandler = (request, response, next) => {
  request.session.destroy((error) => {
    if (error) {
      next(error);
      return;
    }
    response.redirect("/login");
  });
};
