# Test Cases

These cases document the scenarios automated in `tests/`.

## Authentication

### TC_LOGIN_001 - Valid customer login

- **Preconditions:** The demo application is running and the configured demo credentials are valid.
- **Test data:** The configured `TEST_EMAIL` and `TEST_PASSWORD`.
- **Steps:**
  1. Open the login page.
  2. Enter the valid email and password.
  3. Submit the login form.
- **Expected result:** The customer is redirected to the dashboard, the dashboard is displayed, and the customer name is Rahul.

### TC_LOGIN_002 - Invalid password

- **Preconditions:** The demo application is running.
- **Test data:** The configured `TEST_EMAIL` and an incorrect password.
- **Steps:**
  1. Open the login page.
  2. Enter the configured email and an incorrect password.
  3. Submit the login form.
- **Expected result:** The customer remains on the login page and sees an invalid-credentials message.

### TC_LOGIN_003 - Dashboard requires authentication

- **Preconditions:** The browser has no authenticated session.
- **Steps:**
  1. Navigate directly to `/dashboard`.
- **Expected result:** The visitor is redirected to the login page.

## Order history

### TC_ORDERS_001 - Signed-in customer views order history

- **Preconditions:** The demo application is running and the customer is signed in with the configured demo credentials.
- **Steps:**
  1. Open `/orders`.
  2. Review the customer name and listed orders.
- **Expected result:** The order history page identifies Rahul and lists orders `ORD-1001` (Wireless Headphones, Delivered) and `ORD-1002` (Bluetooth Speaker, Shipped).

### TC_ORDERS_002 - Order history requires authentication

- **Preconditions:** The browser has no authenticated session.
- **Steps:**
  1. Navigate directly to `/orders`.
- **Expected result:** The visitor is redirected to the login page and cannot view order history.

## Shopping cart

### User story

As a signed-in customer, I want to add products to my shopping cart, remove products I no longer want, and view all the products in my cart so I can review my selections before checkout.

### TC_CART_001 - Add a product to the cart

- **Preconditions:** The customer is signed in, the cart is empty, and a product is available.
- **Test data:** One available product.
- **Steps:**
  1. Open the product listing or product details page.
  2. Add the selected product to the cart.
  3. Open the cart.
- **Expected result:** The cart contains the selected product with its name, unit price, and quantity of one. The cart item count reflects the addition.

### TC_CART_002 - Remove a product from the cart

- **Preconditions:** The customer is signed in and the cart contains at least two different products.
- **Test data:** Two available products; remove one of them.
- **Steps:**
  1. Open the cart.
  2. Remove one selected product.
  3. Review the remaining cart contents and item count.
- **Expected result:** The removed product is no longer in the cart, the other product remains, and the cart item count and displayed total reflect the removal.

### TC_CART_003 - View all products in the cart

- **Preconditions:** The customer is signed in and the cart contains multiple different products.
- **Test data:** At least three products with known quantities and prices.
- **Steps:**
  1. Add the test products to the cart.
  2. Open the cart.
  3. Review the displayed items, quantities, prices, and total.
- **Expected result:** Every product in the cart is displayed with its quantity and price, and the cart total matches the sum of its line totals.

## Payment processing

### User story

As a signed-in customer with items in my cart, I want to submit payment and place my order so I can complete my purchase and receive a reliable order confirmation.

Payment scenarios use simulated provider responses or test tokens only. They must not use real payment credentials.

### TC_PAYMENT_001 - Successful payment places an order

- **Preconditions:** The customer is signed in, the cart contains products, and a success test token is available.
- **Test data:** Cart contents with a known total and a simulated successful payment token.
- **Steps:**
  1. Proceed from the cart to checkout.
  2. Review the products and order total.
  3. Submit the payment using the success test token.
- **Expected result:** One paid order is created for the signed-in customer with the cart's products and exact total. The customer sees an order confirmation, the order appears in order history, and the cart is cleared.

### TC_PAYMENT_002 - Declined payment does not place an order

- **Preconditions:** The customer is signed in, the cart contains products, and a declined-payment test token is available.
- **Test data:** Cart contents and a simulated declined-payment token.
- **Steps:**
  1. Proceed to checkout and review the order total.
  2. Submit payment using the declined-payment test token.
- **Expected result:** A clear payment error is shown; no paid order or success confirmation is created, and the cart remains available for retry.

### TC_PAYMENT_003 - Checkout requires authentication

- **Preconditions:** The browser has no authenticated session.
- **Steps:**
  1. Navigate directly to checkout or payment.
- **Expected result:** The visitor is redirected to login and cannot submit payment or create an order.

### TC_PAYMENT_004 - Duplicate payment submission is handled once

- **Preconditions:** The customer is signed in, the cart contains products, and a success test token is available.
- **Steps:**
  1. Submit a successful payment for the order.
  2. Repeat the same submission, such as by retrying the request or double-clicking the submit control.
- **Expected result:** Only one charge and one order are recorded, and the customer receives a single order confirmation.

