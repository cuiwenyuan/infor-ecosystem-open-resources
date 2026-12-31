---
title: "Infor Distribution SX.e - Infor 生态开放资源导航站"
description: "Infor Distribution SX.e 批发分销 ERP：与 CloudSuite Distribution 的云演进关系、Total Warehouse Logistics (TWL)、官方文档入口与收购沿革。"
---

# Infor Distribution SX.e

> Infor Distribution SX.e 是面向**批发分销**的经典 ERP，覆盖订单、库存、仓储、定价与财务。其多租户云演进形态为 **CloudSuite Distribution**；中大型全球化分销则对应基于 M3 的 **CloudSuite Distribution Enterprise**（见 [CloudSuite 映射](cloudsuite-map.md)）。

---

## 产品概述

| 项目 | 说明 |
|------|------|
| **产品类型** | 批发分销 ERP |
| **云演进** | **CloudSuite Distribution**（多租户云）；官方中文分销页称 CSD 面向「小型和中低端市场」，CDE 面向「中型、大型及全球化企业」 |
| **仓储模块** | **Total Warehouse Logistics (TWL)**，RF 作业、拣货/包装/发运、周期盘点、套件装配等 |
| **官方文档** | [docs.infor.com — Distribution SX.e 在线帮助（Cloud）](https://docs.infor.com/csdis/2022.x/en-us/sxolh/sx_pore-master.html)（按月更新） |
| **典型行业** | 建材（BMAT）、管道/暖通/空调（PHVAC）、工业用品、电气分销（Capterra 2026 口径） |

> ⚠️ **官网口径说明**：Infor 当前 [All Products 页](https://www.infor.com/en/products) 未单列 SX.e 条目，但官方文档中心持续维护 SX.e 帮助与 TWL 指南；SX.e 与 CloudSuite Distribution 的同源云演进关系见 [Capterra 2026 产品说明](https://www.capterra.com/p/181933/Infor-Distribution-SX-e/) 与北美最大 Infor 分销伙伴 [Aktion 的 FAQ](https://www.aktion.com/?p=15073)。

## 归属沿革（第三方资料，待官方档案进一步核实）

| 阶段 | 说明 | 来源 |
|------|------|------|
| 1970s–1980s | 源自 **GAP** → **Trend** 的分销软件，后发展为 **SX Enterprise** | 行业通行沿革，本轮未取得官方一手页 |
| 2004 | Infor 收购 **Daly.Commerce**（分销/电商软件，同期并购 8 家之一）。⚠️ 该并购与 SX.e 产品线的具体归属关系本轮未取得官方一手说明，不据此推断 SX.e 由 Daly.Commerce 而来 | [MBA 智库](https://wiki.mbalib.com/wiki/Infor%E5%85%AC%E5%8F%B8)、[新浪科技 2008](https://tech.sina.com.cn/it/2008-06-17/02372261929.shtml) |
| 现状 | 本地版 SX.e 与多租户 CloudSuite Distribution 并行维护 | [Infor 官方文档](https://docs.infor.com/csdis/2022.x/en-us/sxolh/sx_pore-master.html)、[Aktion](https://www.aktion.com/?p=15073) |

> ⚠️ **易混点**：**Prophet 21 属于 Epicor（Activant 系），不是 Infor 产品**；与 SX.e 无关。

## 核心能力（官方文档与第三方评测交叉）

- **订单与采购**：多渠道订单管理、客户/供应商产品交叉引用、复杂定价与返利
- **库存**：多地点 SKU 管理、统计预测与动态补货、LIFO/FIFO 估值、批次与序列号
- **仓储（TWL）**：RF 拣货/包装/发运、波次与紧急订单优先、周期盘点、套件（Kit）生产与按单装配、整箱化（Cartonization）
- **增值服务**：贴标、喷涂、组装、套件生产等分销增值加工
- **财务**：应收/应付/总账与批量定价维护
- **云与本地的 TWL 日志差异**：官方文档明确本地版日志位于 `/rd/tmp`，CloudSuite Distribution 存于 `/reports/%TENANT%/logs/`（用 SAPF 查看）

**官方 TWL 文档入口**：
- [SX.e TWL Setup and Administration Guide](https://docs.infor.com/sxe/2021.x/en-us/useradminlist/sxe_11.21.9_twlsag__en-us_70273.pdf)
- [TWL Picking, Packing, Shipping, and Kitting User Guide](https://docs.infor.com/sxe/2021.x/en-us/useradminlist/sxe_11.21.9_twlpickug__en-us_70979.pdf)
- [Distribution SX.e User Guide](https://docs.infor.com/sxe/2021.x/en-us/useradminlist/sxe_11.21.7_sxug_op_en-us_071421_70106.pdf)

## 迁移判断

Aktion（北美 Infor 分销伙伴）给出的评估维度：当增长超出旧系统能力、基础设施风险上升、或报表与可见性需求扩大时，考虑从 SX.e 迁移至 CloudSuite Distribution；也可选择「留在 SX.e、增量现代化、分阶段迁移」三种路径。详见 [Infor Leap](cloudsuite-map.md)。

---

## 相关页面

- [CloudSuite 行业版映射](cloudsuite-map.md) ｜ [Infor WMS](wms.md) ｜ [Infor Compass](infor-compass.md)
- [Infor Rhythm for Commerce](rhythm-commerce.md) ｜ [Infor Nexus 扩展能力](nexus-extensions.md)

---

**最后更新**：2026-12-31
