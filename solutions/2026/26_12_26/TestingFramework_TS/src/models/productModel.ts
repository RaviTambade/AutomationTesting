export type Product = {
  id: string;
  name: string;
  price: number;
};

export type CartItem = Product & { quantity: number };

export const products: Product[] = [
  { id: "wireless-headphones", name: "Wireless Headphones", price: 2499 },
  { id: "bluetooth-speaker", name: "Bluetooth Speaker", price: 1799 },
  { id: "smart-watch", name: "Smart Watch", price: 3499 },
];

export const findProduct = (productId: string): Product | undefined =>
  products.find((product) => product.id === productId);

export const formatPrice = (amount: number): string =>
  new Intl.NumberFormat("en-IN", { style: "currency", currency: "INR" }).format(amount);

export const cartItemCount = (cart: Record<string, number> | undefined): number =>
  Object.values(cart ?? {}).reduce((total, quantity) => total + quantity, 0);

export const getCartItems = (cart: Record<string, number> | undefined): CartItem[] =>
  products
    .filter((product) => (cart?.[product.id] ?? 0) > 0)
    .map((product) => ({
      ...product,
      quantity: cart?.[product.id] ?? 0,
    }));

export const cartTotal = (items: CartItem[]): number =>
  items.reduce((total, item) => total + item.price * item.quantity, 0);
