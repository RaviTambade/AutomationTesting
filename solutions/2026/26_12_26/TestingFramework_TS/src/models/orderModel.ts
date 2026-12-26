import { randomUUID } from "node:crypto";
import type { CartItem } from "./productModel";
import { formatPrice } from "./productModel";

export type Order = {
  id: string;
  date: string;
  items: string;
  total: string;
  status: string;
};

export const sampleOrdersByCustomer: Record<string, Order[]> = {
  Rahul: [
    { id: "ORD-1001", date: "2026-12-12", items: "Wireless Headphones", total: "₹2,499.00", status: "Delivered" },
    { id: "ORD-1002", date: "2026-12-20", items: "Bluetooth Speaker", total: "₹1,799.00", status: "Shipped" },
  ],
};

export const createPaidOrder = (items: CartItem[], total: number): Order => ({
  id: `ORD-${randomUUID().slice(0, 8).toUpperCase()}`,
  date: new Date().toISOString().slice(0, 10),
  items: items.map((item) => `${item.name} x ${item.quantity}`).join(", "),
  total: formatPrice(total),
  status: "Paid",
});
