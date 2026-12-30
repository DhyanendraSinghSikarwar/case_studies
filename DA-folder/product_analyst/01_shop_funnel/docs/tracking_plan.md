# Tracking plan: the events this shop is missing

A tracking plan is the list of events an app must record, agreed between the analyst and the developers before anything is built. The shop records only three events, so the space between "cart" and "purchase" is dark. That is where half of the carts get lost.

## Rules used here

- **Names:** past tense, "Object Action", the same style everywhere: `Cart Viewed`, not `view_cart_page_2`.
- **One event per real action.** Page loads and button presses are different events.
- **Details go in properties**, not in the name: `Payment Failed` with `reason = "card declined"`, not `Payment Failed Card Declined`.
- **Every event carries** `user_id` (after login), `device_id`, `visit_id`, `time` in UTC, `platform`, `app_version`.

## The plan

| Event | When it fires | Properties | Question it answers |
|---|---|---|---|
| `Product Viewed` | Product page is shown | product_id, category, price, in_stock, source | What do people look at, and where do they come from? |
| `Product Added To Cart` | Server confirms the add | product_id, price, quantity, button (`add` or `buy now`) | Explains the 16% of buying visits with no cart event |
| `Cart Viewed` | Cart page is shown | items, cart_value | How many come back to the cart? |
| `Checkout Started` | "Checkout" is pressed | items, cart_value | Is the leak before or after this point? |
| `Delivery Option Chosen` | Choice is saved | option, delivery_cost, delivery_days | Does the delivery cost scare people away? |
| `Payment Started` | "Pay" is pressed | method, amount | Which method do people try? |
| `Payment Failed` | Bank or gateway answers no | method, reason | Is it us or the bank? |
| `Order Completed` | Server saves the order. **Server side**, so a closed browser cannot lose it | order_id, amount, items, method | The number that must match finance |

## Checks before release

1. Buy one test product on each platform and read the events in the live view.
2. `order_id` appears once per order, even if the thank-you page is reloaded.
3. For one full day, `Order Completed` in the tool and orders in the database differ by less than 1%.
4. No personal data in any property: no names, phone numbers, emails or card digits.

## Owner and change rule

The product analyst owns this list. Nobody renames an event. If the meaning changes, a new event is made and the old one is marked "stopped on (date)".
