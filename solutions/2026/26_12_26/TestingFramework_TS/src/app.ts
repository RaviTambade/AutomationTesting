import express from "express";
import session from "express-session";
import dotenv from "dotenv";
import { resolve } from "node:path";
import "./models/session";
import routes from "./routes";

dotenv.config({ path: resolve(__dirname, "../e2etesting/.env") });

const app = express();

app.use(express.urlencoded({ extended: false }));
app.use(session({
  secret: "local-demo-secret-change-for-real-app",
  resave: false,
  saveUninitialized: false,
}));
app.use(express.static(resolve(__dirname, "public"), { index: false }));
app.use(routes);

const baseUrl = process.env.BASE_URL ?? "http://127.0.0.1:5000";
const configuredPort = process.env.PORT ?? new URL(baseUrl).port;
const port = Number(configuredPort || "5000");

app.listen(port, "127.0.0.1", () => {
  console.log(`Demo application listening at ${baseUrl}`);
});
