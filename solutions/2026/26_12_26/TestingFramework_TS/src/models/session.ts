import type { Order } from "./orderModel";

declare module "express-session" {
  interface SessionData {
    customerName?: string;
    cart?: Record<string, number>;
    orders?: Order[];
    checkoutId?: string;
    checkoutCartSignature?: string;
    processedPayments?: Record<string, string>;
  }
}

export {};
