# Acceptance Criteria

Each criterion is verifiable against the corresponding automated test.

| ID | Acceptance criteria | Automated coverage |
| --- | --- | --- |
| AC_LOGIN_001 | Submitting the configured valid credentials redirects to `/dashboard`; the dashboard is visible and identifies the customer as Rahul. | `TC_LOGIN_001` |
| AC_LOGIN_002 | Submitting the configured email with an incorrect password keeps the visitor on `/login` and displays an error containing `Invalid email or password`. | `TC_LOGIN_002` |
| AC_LOGIN_003 | A visitor without an authenticated session who opens `/dashboard` is redirected to `/login`. | `TC_LOGIN_003` |
| AC_ORDERS_001 | A signed-in customer opening `/orders` sees the Order History page and their name, Rahul. | `TC_ORDERS_001` |
| AC_ORDERS_002 | Rahul's order history lists `ORD-1001` with Wireless Headphones and Delivered status, and `ORD-1002` with Bluetooth Speaker and Shipped status. | `TC_ORDERS_001` |
| AC_ORDERS_003 | A visitor without an authenticated session who opens `/orders` is redirected to `/login`; no order history is shown. | `TC_ORDERS_002` |

## Shopping cart

| ID | Acceptance criteria | Coverage status |
| --- | --- | --- |
| AC_CART_001 | Adding an available product places it in the signed-in customer's cart with the correct name, unit price, quantity of one, and updated cart item count. | `TC_CART_001` |
| AC_CART_002 | Removing a product removes only that product; remaining items are preserved, and the cart item count and total are recalculated. | `TC_CART_002` |
| AC_CART_003 | The cart displays every product currently in the cart with its quantity and price; the displayed total equals the sum of each line's price multiplied by quantity. | `TC_CART_003` |

## Payment processing

| ID | Acceptance criteria | Automated coverage |
| --- | --- | --- |
| AC_PAYMENT_001 | Only an authenticated customer can proceed to checkout and submit payment; unauthenticated requests are redirected to login and cannot create an order. | `TC_PAYMENT_003` |
| AC_PAYMENT_002 | Before payment, the order summary contains the customer's cart items and the payable amount exactly matches the cart total. | `TC_PAYMENT_001`, `TC_PAYMENT_002` |
| AC_PAYMENT_003 | A successful payment creates exactly one paid order for the signed-in customer, shows an order confirmation, records the order in order history, and clears the cart. | `TC_PAYMENT_001` |
| AC_PAYMENT_004 | A declined payment displays a clear error, does not create a paid order or success confirmation, and preserves the cart for retry. | `TC_PAYMENT_002` |
| AC_PAYMENT_005 | Retrying or submitting the same payment more than once does not create duplicate charges or orders. | `TC_PAYMENT_004` |
| AC_PAYMENT_006 | Payment tests use simulated responses or provider test tokens; raw payment credentials are not stored or logged. | `TC_PAYMENT_001`–`TC_PAYMENT_004` |
