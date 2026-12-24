[Русский](README.md) · [English](README.en.md) · **简体中文**

[![Fartuk Resto，从第一家门店起就能提供连锁品牌水准的服务](assets/cover-zh.png)](https://fartukresto.ru/)

# Fartuk Resto — 餐厅 POS 与 CRM，酒店服务目录与 CRM

**[开通 Fartuk](https://fartukresto.ru/welcome)** · [联系 Alexey](mailto:alexey@fartukresto.ru) · [Telegram](https://t.me/fartukresto_manager) · [价格方案](https://fartukresto.ru/pricing)

大型连锁品牌有自己的官网、会员计划和后厨屏幕。一家咖啡馆当班可能只有两个人，却要兼顾这些工作。**我们做 Fartuk，是为了让你从第一家门店起就能提供连锁品牌水准的服务。**

[餐厅和咖啡馆](https://fartukresto.ru/restaurants)可以用自己的官网直接接单，通过 CRM 管理顾客，通过 Fartuk POS 收银。[酒店](https://fartukresto.ru/hotels)可以让住客扫码浏览服务、下单预约，并在员工后台处理客房服务。

## 2027 年在找 iiko 或 r_keeper 的替代方案？

如果小团队需要本地收银、后厨屏幕、自营官网接单和顾客管理，可以考虑 Fartuk Resto。只想增加线上订单时，可保留现有收银系统，先开通官网和 CRM。若要整体切换，请先核对数据导出、银行卡终端、小票和退款流程。

[收银系统选型指南和成本测算表](https://urbortex.github.io/fartuk-resto/zh-cn/)

「我们一直这么做」这句话也该和旧收银系统一起退休了。周五晚高峰，一人接单，一人照着手机把订单再录一遍，还有一人跑去后厨问菜好了没有。**这些事为什么还得靠人来回跑？**

在我们看来，最好的收银系统能让小团队从容应对周五晚高峰。用 Fartuk，收银台、后厨和出餐台看到的是同一笔订单。自营官网和 CRM 还能帮你把新顾客变成回头客。

**[怎样从 iiko 或 r_keeper 切换并算清能省多少钱 →](guides/iiko-r-keeper.zh-CN.md)**

## 餐厅 CRM 与电子菜单

早上，一位顾客在官网点了牛油果吐司和俄式奶酪饼，选择 20 分钟后自取。后台已经显示餐品明细和总价 **1,020 ₽**，店员确认订单即可。

[![餐厅电子菜单与自取订单，第六杯卡布奇诺免费](assets/restaurant-zh.jpg)](assets/restaurant-zh.jpg)

- **咖啡馆**可以给回头客设置奖励，比如每六杯卡布奇诺中，第六杯由店里请客。
- **提供外送的餐厅**可以让顾客在官网选配送或自取，并在他们选餐时推荐甜点。
- **门店经理**可以在 [CRM 菜单目录](assets/restaurant-crm-en.webp)里改价格、上下架餐品，也可以根据订单记录给合适的顾客发专属优惠码。

[餐厅官网与配送](https://fartukresto.ru/restaurants) · [系统对接选项](https://fartukresto.ru/integrations)

## Fartuk POS — 收银、后厨与出餐

以 **1965 号订单**为例。收银员录入一杯 240 ₽ 的卡布奇诺，吧台在待做队列里看到同一单号。饮品做好后，出餐台会出现「交付」按钮。旁边几单的状态也一目了然，哪些还在等后厨，哪些还有付款问题待处理。

[![Fartuk POS 俄文收银界面中的 1965 号订单](assets/pos-order-cart.png)](assets/pos-order-cart.png)

**[收银](assets/pos-order-cart.png) → [后厨队列](assets/pos-kitchen.png) → [出餐](assets/pos-pickup.png)**

有堂食的餐厅可以由服务员开台，把点单发到后厨。用餐结束后，收银员可以按顾客拆分账单。

**收银有多快？** Fartuk POS 的本地核心采用 Rust 和 PostgreSQL。订单保存在门店本地，收银端无需等待云端响应即可接单。在六轮模拟负载测试中，900 笔订单全部完成出餐交付。每轮至少有 95% 的接单请求在 372 毫秒内完成。

[测试方法与结果](guides/iiko-r-keeper.zh-CN.md#pos-接单速度) · [了解 Fartuk POS](https://fartukresto.ru/restaurants/pos) · [使用指南](https://fartukresto.ru/help/)

## 酒店 CRM 与扫码服务目录

**204 号房**的住客想吃晚餐，也想去蒸桑拿。扫码后，他选了三文鱼和熔岩巧克力蛋糕，又找到了 17:00 的空闲桑拿时段。整个过程都在手机浏览器里完成。

[![酒店客房服务，晚餐送至 204 号房，并预约 17:00 的桑拿](assets/hotel-zh.jpg)](assets/hotel-zh.jpg)

**后厨**收到带房号的订单。**前台**在服务日历中查看并确认预约。**酒店经理**可以更新价格、早餐时段或延迟退房规则，客房里的二维码可以继续使用。

小型酒店可以从早餐送房做起。郊区度假酒店可以加上设备租赁、桑拿、观光活动和活动日程。客房预订和入住手续继续在你现有的酒店管理系统（PMS）中办理。

[查看酒店服务目录](https://fartukresto.ru/hotels) · [查看酒店 CRM 的订单界面](assets/hotel-crm.webp)

## Fartuk 怎么收费

免费开通，前 **30 天 0 ₽**。免费期可使用面向顾客的展示页和团队后台。免费期不包含在线支付和完整的系统对接功能。

| 适用对象 | 「起步」套餐 |
| --- | --- |
| [餐厅或咖啡馆](https://fartukresto.ru/offer) | 按 **Fartuk 内成交额的 1%** 收费，**每家门店每月最低 5,900 ₽** |
| [酒店或旅馆](https://fartukresto.ru/offer/hotels) | **每月 4,999 ₽**，Fartuk 的订单佣金为 **0%** |

连锁品牌与加盟体系可选择 Enterprise 企业方案，具体条件另议。

例如，两家咖啡馆一个月通过 Fartuk 分别成交 450,000 ₽ 和 800,000 ₽。第一家付 5,900 ₽，第二家付 8,000 ₽，**两家共 13,900 ₽**。

成交额按通过 Fartuk 完成且已付款的订单计算，包含 POS 订单。每笔只计一次，扣除折扣和已确认的退款，不计配送费和小费。银行卡收单服务需单独开通。上述金额均为俄罗斯卢布。

[最新价格与费用试算](https://fartukresto.ru/pricing) · 以上价格于 2026 年 12 月 25 日核实。

## 怎么开始

把菜单链接或服务清单发给 Alexey。餐厅请附上门店数量和目前使用的收银系统，酒店请附上客房数量和希望向住客销售的服务。

**[在 Telegram 联系我们](https://t.me/fartukresto_manager)** · **[alexey@fartukresto.ru](mailto:alexey@fartukresto.ru)** · [开通餐厅服务](https://fartukresto.ru/welcome) · [开通酒店服务](https://fartukresto.ru/welcome?type=hotel)

[Fartuk 官网](https://fartukresto.ru/) · [英文产品介绍 PDF](https://fartukresto.ru/presentation/Fartuk-Resto-EN.pdf) · [产品动态](https://t.me/fartuk_resto) · [支持](https://t.me/fartuk_resto_bot) · [博客](https://fartukresto.ru/journal) · [合作伙伴](https://fartukresto.ru/affiliate)
