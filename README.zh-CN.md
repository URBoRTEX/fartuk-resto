[Русский](README.md) · [English](README.en.md) · **简体中文**

[![Fartuk Resto，从第一家门店起就能提供连锁品牌水准的服务](assets/cover-zh.png)](https://fartukresto.ru/)

# Fartuk Resto — 餐厅 POS 与 CRM，酒店服务目录与 CRM

**[预约餐厅演示（英文表单）](https://fartukresto.ru/en/welcome?type=restaurant&contact=1&utm_source=github&utm_medium=referral&utm_campaign=fartuk_direct_2027&utm_content=gh_readme_zh_restaurant)**<br>
**[预约酒店演示（英文表单）](https://fartukresto.ru/en/welcome?type=hotel&contact=1&utm_source=github&utm_medium=referral&utm_campaign=fartuk_direct_2027&utm_content=gh_readme_zh_hotel)**

[联系 Alexey](mailto:alexey@fartukresto.ru) · [Telegram](https://t.me/fartukresto_manager) · [价格方案（英文）](https://fartukresto.ru/en/pricing)

大型连锁品牌有自己的官网、会员计划和后厨屏幕。一家咖啡馆当班可能只有两个人，却要兼顾这些工作。**我们做 Fartuk，是为了让你从第一家门店起就能提供连锁品牌水准的服务。**

[餐厅和咖啡馆](https://fartukresto.ru/restaurants)可以用自己的官网直接接单，通过 CRM 管理顾客，通过 Fartuk POS 收银。[酒店](https://fartukresto.ru/hotels)可以让住客扫码浏览服务、下单预约，并在员工后台处理客房服务。

## 2027 年在找 iiko 或 r_keeper 的替代方案？

如果小团队需要本地收银、后厨屏幕、自营官网接单和顾客管理，可以考虑 Fartuk Resto。只想增加线上订单时，可保留现有收银系统，先开通官网和 CRM。若要整体切换，请先核对数据导出、银行卡终端、小票和退款流程。

**[下载俄文成本测算表](https://raw.githubusercontent.com/URBoRTEX/fartuk-resto/main/guides/pos-cost.xlsx)** · [晚高峰订单测试](https://urbortex.github.io/fartuk-resto/zh-cn/#shift)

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

[在后厨屏幕查看 27 号订单（俄语演示）](https://fartukresto.ru/restaurants/video?t=16) · [测试方法与结果](guides/iiko-r-keeper.zh-CN.md#pos-接单速度) · [了解 Fartuk POS](https://fartukresto.ru/restaurants/pos) · [使用指南](https://fartukresto.ru/help/)

## 酒店 CRM 与扫码服务目录

**204 号房**的住客想吃晚餐，也想去蒸桑拿。扫码后，他选了三文鱼和熔岩巧克力蛋糕，还提交了 17:00 使用桑拿房的申请。整个过程都在手机浏览器里完成。

[![酒店客房服务，晚餐送至 204 号房，并申请预约 17:00 的桑拿](assets/hotel-zh.jpg)](assets/hotel-zh.jpg)

**后厨**收到带房号的订单。**前台**核对服务日历后，再向住客确认时间。**酒店经理**可以更新价格、早餐时段或延迟退房规则，客房里的二维码可以继续使用。

小型酒店可以从早餐送房做起。郊区度假酒店可以加上设备租赁、桑拿、观光活动和活动日程。客房预订和入住手续继续在你现有的酒店管理系统（PMS）中办理。

[查看酒店服务目录](https://fartukresto.ru/hotels) · [查看酒店 CRM 的订单界面](assets/hotel-crm.webp) · [住客如何查看送餐进度（俄语演示）](https://fartukresto.ru/hotels/video?t=20)

**[用五个步骤检查酒店交接班流程](https://urbortex.github.io/fartuk-resto/zh-cn/hotel/#checklist)**。接班同事能从晚餐订单中查到房号，并在桑拿日程里查到已确认的时间吗？可在线逐项勾选，也可打印成一页。

## Fartuk 怎么收费

已有收银系统的门店可以单独开通点餐官网和 CRM。如果还需要收银和后厨屏幕，可以选 POS + CRM。收银系统的试点需提前协商。点餐页面和 CRM 就绪后，单店可**免费试用 30 天**，无需绑定银行卡，试用结束后不会自动转为付费订阅。

| 选择的服务 | 俄罗斯市场固定月费 |
| --- | ---: |
| [POS](https://fartukresto.ru/restaurants/pos) 收银、堂食、后厨和出餐 | 每店 3,500 卢布 |
| [CRM](https://fartukresto.ru/restaurants/crm) 官网、订单、顾客档案和会员计划 | 每店 4,000 卢布 |
| [POS + CRM](https://fartukresto.ru/pricing) 堂食和线上接单 | 每店 5,900 卢布 |
| [酒店](https://fartukresto.ru/offer/hotels) 客房点餐和服务预约 | 每家酒店 4,999 卢布，Fartuk 不收订单佣金 |

每家门店的月度计费营业额低于 600,000 卢布时，只收固定月费。达到或超过 600,000 卢布时，当月只按全部计费营业额的 1% 收费。按所选套餐统计已付款且已完成的订单中的商品金额，扣除折扣和已确认的退款。配送费、小费、订阅费、外部订单、测试订单、未付款订单及已取消订单均从计算中剔除。如果在订单计入营业额的月份结算结束后才确认退款，应从下一个计费月的营业额中扣除这笔退款。POS + CRM 按门店合并计算营业额，门槛只适用一次。两套系统都处理过的订单只计一次。

订阅费由门店支付，顾客无需承担这笔费用。

**以两家使用 POS + CRM 的咖啡馆为例。** 在未预付的情况下，第一家月度计费营业额为 450,000 卢布，当月付 5,900 卢布。第二家的营业额为 800,000 卢布，当月付 8,000 卢布。两家当月共付 **13,900 卢布**。

[查看价格](https://fartukresto.ru/pricing) · [2026 年 12 月 30 日版俄文条款](https://fartukresto.ru/offer/2026-12-30)。双方需书面确认套餐、门店、期限和首个计费月，并注明适用本版本。已有合同的客户请核对所适用的条款版本。

## 打烊之后

甜点打折后，一家咖啡馆的销量从 20 份增至 25 份，营业额却没变。要卖出多少份才能抵消新增的成本？[用英文计算器试算折扣方案](https://fartukresto.ru/en/restaurants/loyalty/happy-hours#calculation-title)。[俄语指南和计算表](guides/after-shift.md)还介绍了如何评估回头客的积分抵扣，以及延长客房送餐时间需要支付的额外费用。

## 怎么开始

把菜单链接或服务清单发给 Alexey。餐厅请附上门店数量和目前使用的收银系统，酒店请附上客房数量和希望向住客销售的服务。

**[在 Telegram 联系我们](https://t.me/fartukresto_manager)** · **[alexey@fartukresto.ru](mailto:alexey@fartukresto.ru)** · [自助开通餐厅服务（英文）](https://fartukresto.ru/en/welcome) · [自助开通酒店服务（英文）](https://fartukresto.ru/en/welcome?type=hotel)

[Fartuk 官网](https://fartukresto.ru/) · [英文产品介绍 PDF](https://fartukresto.ru/presentation/Fartuk-Resto-EN.pdf) · [产品动态](https://t.me/fartuk_resto) · [「После смены」餐饮与酒店交流群（俄语）](https://t.me/fartuk_club) · [支持](https://t.me/fartuk_resto_bot) · [博客](https://fartukresto.ru/journal) · [合作伙伴](https://fartukresto.ru/affiliate)
