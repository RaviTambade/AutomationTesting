import express, { type Request, type Response } from "express";
import session from "express-session";
import { settings } from "../config/settings";

declare module "express-session" {
  interface SessionData {
    customerName?: string;
  }
}

const app = express();
app.use(express.urlencoded({ extended: false }));
app.use(session({
  secret: "local-demo-secret-change-for-real-app",
  resave: false,
  saveUninitialized: false,
}));

const loginHtml = (error: string | null = null) => `<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Transflower Retail | Login</title></head>
<body><main><h1>Transflower Retail Store</h1><h2>Customer Login</h2>
${error ? `<p id="errorMessage" role="alert">${error}</p>` : ""}
<form method="post" action="/login">
<label for="email">Email</label><input id="email" name="email" type="email" autocomplete="username" required>
<label for="password">Password</label><input id="password" name="password" type="password" autocomplete="current-password" required>
<button id="loginButton" type="submit">Login</button></form></main></body></html>`;

const dashboardHtml = (customerName: string) => `<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Customer Dashboard</title></head>
<body><main id="dashboard"><h1>Welcome, <span id="customerName">${customerName}</span></h1>
<p>You are signed in to Transflower Retail Store.</p>
<form method="post" action="/logout"><button id="logoutButton" type="submit">Logout</button></form>
</main></body></html>`;

app.get("/", (_request: Request, response: Response) => response.redirect("/login"));

app.get("/login", (_request: Request, response: Response) => {
  response.send(loginHtml());
});

app.post("/login", (request: Request, response: Response) => {
  const email = String(request.body.email ?? "");
  const password = String(request.body.password ?? "");
  if (email === "rahul@test.com" && password === "Test@123") {
    request.session.customerName = "Rahul";
    return response.redirect("/dashboard");
  }
  return response.status(401).send(loginHtml("Invalid email or password"));
});

app.get("/dashboard", (request: Request, response: Response) => {
  if (!request.session.customerName) {
    return response.redirect("/login");
  }
  return response.send(dashboardHtml(request.session.customerName));
});

app.post("/logout", (request: Request, response: Response) => {
  request.session.destroy(() => response.redirect("/login"));
});

const port = Number(new URL(settings.baseUrl).port || "5000");
app.listen(port, "127.0.0.1", () => {
  console.log(`Demo application listening at ${settings.baseUrl}`);
});
