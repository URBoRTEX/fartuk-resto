[← Fartuk Resto](../README.en.md) · [Русский](iiko-r-keeper.md) · **English** · [简体中文](iiko-r-keeper.zh-CN.md)

# An alternative to iiko and r_keeper in 2027

**Fartuk Resto is an alternative to iiko and r_keeper for cafés and restaurants that need an on-site POS, a kitchen display, their own delivery website, and a CRM for repeat orders.** It’s built for the small team that serves the dining room, prepares takeaway, and takes orders online in the same shift.

A slick screenshot makes it easy to pick a POS. Try making that call at 7:30 p.m. on a Friday. The salmon has sold out, table seven wants three separate bills, and someone at the counter is already waiting for a cappuccino.

## Put it through one shift

Use the same dishes, workstations, and equipment. Run through the list on your current system, then on Fartuk.

| Situation | What to check |
| --- | --- |
| The salmon sells out | How many steps does it take to remove the dish from online ordering? Open the menu on another phone to check the result. |
| Three guests share a table | Send the dishes to the kitchen and split the bill. Do the three payments add up to the order total? |
| A cappuccino to go | Find order #1965 on the [register](../assets/pos-order-cart.png), the [kitchen display](../assets/pos-kitchen.png), and the [pickup screen](../assets/pos-pickup.png). Can you see what’s ready to hand over? |
| An order comes in online | See where the order lands and what staff have to enter again. Check the items, address, discount, and whether it’s for pickup or delivery. |
| The connection drops | Check local order handling, card payment, fiscal receipt issuance, and recovery after the connection returns. Test each one separately. |
| A guest comes back | Find their purchase in the CRM. Can you apply a reward or promo code under your own rules? |

[![Fartuk POS pickup screen with order #1965 ready to hand over and nearby orders still in progress](../assets/pos-pickup.png)](../assets/pos-pickup.png)

## Where to look for savings

Pull one month of actual costs for one location. Include the POS, kitchen displays, support, website, CRM, loyalty, integrations, and fees. List data migration, equipment, and training costs separately.

**An example.** One location processes 800,000 RUB per month through Fartuk. On the [Start plan](https://fartukresto.ru/en/pricing), that costs 8,000 RUB. Say your comparable setup currently costs 13,000 RUB per month and switching costs 20,000 RUB. With everything else equal, you save 5,000 RUB per month. The switch pays for itself in four months.

The 13,000 RUB and 20,000 RUB figures are illustrative. Use your own bills and onboarding quote. At the same sales volume, if your current setup costs 7,000 RUB per month, the Fartuk subscription in this example costs 1,000 RUB more per month.

## POS performance

Of 900 order acceptance requests, 159 took longer than 300 ms. All 900 orders reached pickup.

On December 16, 2026, the Fartuk team tested the local POS core built with Rust and PostgreSQL. Eight local HTTPS clients sent orders to one register. Each order had two items and generated one ticket for the kitchen and one for the bar. Payment and fiscal receipt issuance were simulated in software.

| Orders per 15 minutes | Runs | Accepted and handed over | Order acceptance p95 |
| --- | --- | --- | --- |
| 120 orders | 3 | 360 of 360 | 363–371 ms |
| 180 orders | 3 | 540 of 540 | 359–372 ms |

The p95 is the time within which at least 95% of requests finished in a run. Timing starts when the client sends the command to accept the order. Measured from the first menu read and including creation of the draft order, p95 was **765–899 ms**. These measurements reflect a synthetic workload on a local network. They exclude bank response time, receipt printing, and food preparation.

[Six test runs in CSV format](pos-load.csv) · The p95 calculation uses the nearest-rank method. To compare with another POS, measure both on the same equipment with the same workload.

## How to switch from iiko or r_keeper

1. **List what’s at your location.** How many registers, dining rooms, and kitchen stations do you have? Which card terminals, printers, and fiscal devices do you use?
2. **Check the data export.** Review categories, prices, modifiers, recipe and costing sheets, and stock levels. What you can migrate depends on your version and available data.
3. **Run a shift on your own equipment.** Check the kitchen workflow, split bills, payments, receipts, refunds, shift close, and recovery after a connection loss.
4. **Compare the results.** Check the totals, the number of manual steps, and the full monthly cost. Agree on a switchover date and how to return to the previous system if needed.

**Can you keep your current POS?** Yes. You can start with the [website and CRM](https://fartukresto.ru/en/restaurants). The iikoFront V9 integration can export the menu and list of unavailable items for a selected dining room. Confirm separately whether online orders can be sent to the register in your setup.

[Discuss switching on Telegram](https://t.me/fartukresto_manager) · [Email Alexey](mailto:alexey@fartukresto.ru) · [Integrations](https://fartukresto.ru/en/integrations) · [Fartuk POS](https://fartukresto.ru/en/restaurants/pos)
