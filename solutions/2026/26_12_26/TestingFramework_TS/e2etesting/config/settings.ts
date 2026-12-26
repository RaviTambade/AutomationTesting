import dotenv from "dotenv";
import { resolve } from "node:path";

dotenv.config({ path: resolve(__dirname, "../.env") });

export const settings = {
  baseUrl: (process.env.BASE_URL ?? "http://127.0.0.1:5000").replace(/\/$/, ""),
  testEmail: process.env.TEST_EMAIL ?? "rahul@test.com",
  testPassword: process.env.TEST_PASSWORD ?? "Test@123",
  headless: (process.env.HEADLESS ?? "true").toLowerCase() === "true",
};
