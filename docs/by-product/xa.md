---
title: "Infor XA（原 MAPICS）- Infor 生态开放资源导航站"
description: "Infor XA 经典离散制造 ERP 资源导航：IBM MAPICS 血统、IBM i 平台、IDF 开发框架、版本口径与 Compass 长期支持。"
---

# Infor XA（原 MAPICS）

> Infor XA 是面向**离散制造**的经典企业级 ERP，运行于 **IBM i（IBM Power Systems）** 平台。前身是 IBM 的 **MAPICS**——早期 MRP/MRP II 史上的标志性软件，2005 年随 MAPICS Inc. 被 Infor 收购后更名为 Infor XA，现由 [Infor Compass](infor-compass.md) 长期维护。

---

## 产品概述

| 项目 | 说明 |
|------|------|
| **产品类型** | 离散制造 ERP |
| **前身** | **MAPICS**（Manufacturing, Accounting and Production Information Control Systems） |
| **平台** | IBM i / IBM Power Systems；核心业务逻辑为 RPG + CL，辅以 Java / XML 扩展 |
| **support 单元** | [Infor Compass](infor-compass.md)（官网 Compass Products → Manufacturing） |
| **部署** | 官方称支持**混合云与本地部署**（mixed cloud and on-premises） |
| **制造模式** | ETO（按工程订单）、项目/合同制造、CTO（按配置订单）、MTO、MTS、重复生产、大批量重复制造 |
| **开发工具** | **Infor Development Framework (IDF)**，元数据驱动、发布透明（release transparency） |

**官方产品页**：[Infor XA](https://www.infor.com/products/xa)

## 收购与历史沿革（逐条标注来源）

| 时间 | 事件 | 依据 |
|------|------|------|
| **1977 / 1978** | IBM 推出 MAPICS（MRP 软件包）。⚠️ **口径分歧**：[Wikipedia/Infor XA](https://en.wikipedia.org/wiki/Infor_XA) 记 **1977**；[PCMag](https://www.pcmag.com/encyclopedia/term/mapics) 与 [MBA 智库百科](https://wiki.mbalib.com/wiki/Infor%E5%85%AC%E5%8F%B8) 记 **1978**。本站不武断取舍，并列两说 | 第三方 |
| **1993** | IBM 将 MAPICS 出售给 Marcam Corporation | Wikipedia / PCMag |
| **1997** | Marcam 分拆，MAPICS Incorporated 成立（曾于 NASDAQ 上市：MAPX） | Wikipedia / MBA 智库 |
| **2003-02** | MAPICS Inc. 完成收购 Frontstep（其产品即 **SyteLine**，后成为 CloudSuite Industrial 底座） | [MBA 智库](https://wiki.mbalib.com/wiki/Infor%E5%85%AC%E5%8F%B8) / Wikipedia |
| **2005-04** | **Infor 收购 MAPICS Inc.**，MAPICS 更名为 **Infor XA**；官方 20 周年新闻稿亦记「2005 – Adds powerful SyteLine ERP for industrial manufacturing with the acquisition of MAPICS」 | [Infor 20 周年官方稿](https://www.infor.com/news/infor-celebrates-20-years-industry-first-industry-always) / Wikipedia |

> **易混点**：MAPICS 既是 XA 的前身，也是 2003 年 SyteLine（经 Frontstep）的短暂母公司，但 **XA 与 SyteLine 是两条不同的产品线**——XA 是 IBM i / RPG 血统，SyteLine 是 Progress/.NET 与云血统（见 [CloudSuite 映射](cloudsuite-map.md)）。

## 官方功能与数字

依据 [Infor XA 官方页](https://www.infor.com/products/xa)：

- **生产运营**：高级计划与排程（APS）、S&OP、无纸化 MES（触摸屏 + 条码采集）、嵌入式情境分析
- **财务管理**：5 个高度集成应用覆盖 AP / AR / 现金管理 / 总账 / 财务报表，支持 Excel 接口日记账与报表
- **开发与升级**：IDF 支持个性化、修改与扩展，同时保持「release transparency」——平滑升级不影响定制与扩展应用
- **官方页面数字**（厂商自述，引用请标注「据 Infor 官方」）：
  - **40%**：相比运行于其他平台的 ERP 系统，IT 支出更少
  - **0 / near zero**：升级时处理修改与扩展所需时间接近零
  - **5X–10X**：系统修改与扩展开发速度较传统方式快 5–10 倍

> ⚠️ **版本号口径**：官方 XA 产品页未标注当前稳定版本号；第三方资料记 **Release 10**（Wikipedia），IT Jungle 采访报道 [《Why Infor's IDF Is Important for Customer Innovation》](https://www.itjungle.com/2022/05/25/why-infors-idf-is-important-for-customer-innovation/) 提及「XA 10-plus release」。具体版本请以 Infor 客户中心/合同为准。

## 技术栈与 IDF

IT Jungle 2022 采访报道 [《Why Infor's IDF Is Important for Customer Innovation》](https://www.itjungle.com/2022/05/25/why-infors-idf-is-important-for-customer-innovation/)（采访 Infor 产品开发副总裁 Robert Russell）明确 **IDF 是 XA(MAPICS)、LX(BPCS)、System21 三条 IBM i 产品线的共同战略扩展框架**：

- 元数据驱动、多用户界面、单一代码库；Java 基础（最初由 MAPICS 开发）
- 子组件：PowerLink（Windows 客户端）、Link Manager（管理端）、**Net-Link**（浏览器客户端，逐步取代 PowerLink）、System-Link（XML 事务接口）、Enterprise Integrator（服务端扩展对象）
- 运行时配置与定制，而非编译时；支持低代码/无代码方式扩展字段与逻辑
- 从依赖 Wintel 运行 IDF 转向 Net-Link，降低对 Windows 客户端的依赖

---

## 中国区相关性

- MAPICS 于 2005 年随收购进入 Infor 中国客户体系，国内存在 MAPICS / XA 存量 installations 与 4GL/RPG 技术人群（[MBA 智库](https://wiki.mbalib.com/wiki/Infor%E5%85%AC%E5%8F%B8)：「通过收购 Mapics 切入了中国市场」）
- 与第四班、BPCS/LX、System21 同属 Infor 在中国市场的「收购遗产」存量池；招聘与运维需求见 [行业动态](../resources/news.md)

---

## 相关页面

- [Infor Compass](infor-compass.md) ｜ [Infor LX](lx.md) ｜ [Infor System21](system21.md)
- [Infor Fourth Shift（四班）](fourth-shift.md) ｜ [Infor VISUAL](visual.md)
- [CloudSuite 行业版映射](cloudsuite-map.md) ｜ [Infor LN](ln.md)

---

**最后更新**：2026-12-31
