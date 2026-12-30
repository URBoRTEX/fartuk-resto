[Русский](README.md) · **English** · [简体中文](README.zh-CN.md)

[![Fartuk Resto. Chain-level service from your first location.](assets/cover-en.png)](https://fartukresto.ru/en)

# Fartuk Resto — restaurant POS and CRM, hotel service catalog and CRM

**[Get started with Fartuk](https://fartukresto.ru/en/welcome)** · [Email Alexey](mailto:alexey@fartukresto.ru) · [Telegram](https://t.me/fartukresto_manager) · [Pricing](https://fartukresto.ru/en/pricing)

A large chain has its own website, a loyalty program, and kitchen display screens. At your coffee shop, two people on shift might handle all of it. **We built Fartuk for teams that want to run their first location with the tools a chain uses.**

For [restaurants and cafés](https://fartukresto.ru/en/restaurants), Fartuk brings together a direct ordering website, guest CRM, and Fartuk POS. For [hotels](https://fartukresto.ru/en/hotels), it offers a QR-code service catalog, room service, and a staff dashboard.

## Looking for an iiko or r_keeper alternative in 2027?

Consider Fartuk Resto if a small team needs a local POS, a kitchen display, direct ordering and guest CRM. If online ordering is your only priority, you can start with the website and CRM and keep your register. For a full switch, check data exports, card terminals, receipts and refunds first.

**[Download the cost worksheet in Russian](https://raw.githubusercontent.com/URBoRTEX/fartuk-resto/main/guides/pos-cost.xlsx)** · [Rush-hour order test](https://urbortex.github.io/fartuk-resto/en/#shift)

“We’ve always done it this way” deserves to go in the bin. If one person takes the order on a Friday night, another keys it in from a phone, and a third runs to the kitchen to see if it’s ready, **why the hell is your team still doing all that by hand?**

For us, the best POS is the one that gets a small team through the Friday rush. With Fartuk, the cashier, kitchen and pickup counter all see the same order. Your website and CRM give first-time customers a reason to come back.

**[How to switch from iiko or r_keeper and calculate the savings →](guides/iiko-r-keeper.en.md)**

## Restaurant CRM and digital menu

A guest orders avocado toast and syrniki from your website in the morning. They choose pickup in 20 minutes. The team dashboard already shows the items and the total of **1,020 RUB**. A staff member just needs to confirm the order.

[![Restaurant digital menu with a pickup order and every sixth cappuccino on the house](assets/restaurant-en.jpg)](assets/restaurant-en.jpg)

- **Coffee shops** can reward repeat visits. Make every sixth cappuccino on the house, for example.
- **Cafés that deliver** can offer delivery or pickup on their own website and suggest a dessert while guests build their order.
- **Managers** can update prices and item availability in the [CRM catalog](assets/restaurant-crm-en.webp). Order history helps you decide who should get a personal promo code.

[Restaurant website and delivery](https://fartukresto.ru/en/restaurants) · [Integration options](https://fartukresto.ru/en/integrations)

## Fartuk POS — register, kitchen, and pickup

Take order **#1965**. The cashier adds a cappuccino for 240 RUB. The bar sees the same number in its queue. When the drink is ready, the pickup screen shows a button to hand it over. Other orders show which ones are still with the kitchen and which still need payment.

[![Fartuk POS register with order #1965. The register interface is in Russian.](assets/pos-order-cart.png)](assets/pos-order-cart.png)

**[Register](assets/pos-order-cart.png) → [Kitchen queue](assets/pos-kitchen.png) → [Pickup](assets/pos-pickup.png)**

In a dine-in restaurant, the server opens a table and sends dishes to the kitchen. At the end of dinner, the cashier can split the bill among the guests.

**How fast is the register?** The local Fartuk POS core is written in Rust and uses PostgreSQL. Orders are stored on site. The register can accept an order without waiting for a response from the cloud. Across six synthetic load tests, all 900 orders made it through pickup. In each run, at least 95% of order acceptance requests took 372 ms or less.

[Order 27 on the kitchen display](https://fartukresto.ru/en/restaurants/video?t=16) · [Test method and measurements](guides/iiko-r-keeper.en.md#pos-performance) · [About Fartuk POS](https://fartukresto.ru/en/restaurants/pos) · [Help center](https://fartukresto.ru/help/)

## Hotel CRM and QR-code service catalog

The guest in room **204** wants dinner and a sauna session. They scan the QR code, order salmon and chocolate fondant, and find an open slot at 5 p.m. It all opens in their phone browser.

[![Hotel room service with dinner for room 204 and a sauna booking at 5 p.m.](assets/hotel-en.jpg)](assets/hotel-en.jpg)

**The kitchen** gets the order with the room number. **The front desk** sees the reservation in the service calendar and confirms it. **The manager** can change prices, breakfast hours, or late checkout terms. The QR codes in the rooms stay the same.

A small hotel can start with in-room breakfast. A country hotel can add equipment rentals, sauna sessions, excursions, and an events calendar. Room bookings and check-in stay in your property management system (PMS).

[Explore the hotel catalog](https://fartukresto.ru/en/hotels) · [See an order in the hotel CRM](assets/hotel-crm.webp) · [How a guest checks a room service order](https://fartukresto.ru/en/hotels/video?t=20)

## Fartuk pricing

If you already have a register, you can start with the ordering website and CRM. For a register, kitchen display and online orders together, choose POS + CRM. We arrange POS pilots in advance. The **30-day free trial** for one location starts when the storefront and CRM are ready. No card is required. Paid access doesn’t start automatically.

| What you need | Base monthly fee in Russia |
| --- | ---: |
| [POS](https://fartukresto.ru/en/restaurants/pos) for the register, dining room, kitchen and pickup | RUB 3,500 per location |
| [CRM](https://fartukresto.ru/en/restaurants/crm) for the website, orders, guest records and loyalty | RUB 4,000 per location |
| [POS + CRM](https://fartukresto.ru/en/pricing) for in-person and online orders | RUB 5,900 per location |
| [Hotels](https://fartukresto.ru/en/offer/hotels) for in-room orders and services | RUB 4,999 per hotel with no Fartuk commission on orders |

All three restaurant plans include the first **RUB 600,000** in monthly sales per location. Add **1% only on the amount above that threshold**. Use the value of items in paid, completed orders processed under your plan, after discounts and confirmed refunds. If a refund is confirmed after the month of the order closes, deduct it from sales for the next billing month. Exclude delivery fees, tips, subscription fees, external orders and test orders. POS + CRM has one threshold per location. Count each order once, even if it goes through both systems.

The example assumes no guest service fee. If the parties agree separately to the guest service fee option for a location, the restaurant pays only the fixed subscription fee.

**Two coffee shops on POS + CRM.** With RUB 450,000 in monthly sales, the first shop pays RUB 5,900. With RUB 800,000, the second pays RUB 5,900 plus RUB 2,000 on the excess. Together they pay **RUB 13,800 for the month**.

[Calculate your fee](https://fartukresto.ru/en/pricing) · [POS, CRM and POS + CRM terms](https://fartukresto.ru/en/offer/2026-12-28). Both parties agree in writing on the plan, location, term and first billing month, citing this version of the terms. Existing customers should check which terms apply to their agreement.

## After the shift

A café lowered the price of a dessert and sold 25 portions instead of 20. Revenue stayed flat. How many portions would cover the extra costs? [Try your own numbers in the happy hour calculator](https://fartukresto.ru/en/restaurants/loyalty/happy-hours#calculation-title). The [Russian guide and workbook](guides/after-shift.md) also cover loyalty rewards and the extra cost of keeping room service open late.

## Get started

Send Alexey a link to your menu or a list of your services. For a restaurant, include your location count and current POS. For a hotel, include your room count and the services you want to sell to guests.

**[Message us on Telegram](https://t.me/fartukresto_manager)** · **[alexey@fartukresto.ru](mailto:alexey@fartukresto.ru)** · [Get started as a restaurant](https://fartukresto.ru/en/welcome) · [Get started as a hotel](https://fartukresto.ru/en/welcome?type=hotel)

[Fartuk website](https://fartukresto.ru/en) · [Presentation PDF](https://fartukresto.ru/presentation/Fartuk-Resto-EN.pdf) · [News](https://t.me/fartuk_resto) · [After the Shift on Telegram (in Russian)](https://t.me/fartuk_club) · [Support](https://t.me/fartuk_resto_bot) · [Journal](https://fartukresto.ru/en/journal) · [Partners](https://fartukresto.ru/en/affiliate)
