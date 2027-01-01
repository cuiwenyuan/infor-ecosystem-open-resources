---
title: "Infor LX（原 BPCS）- Infor 生态开放资源导航站"
description: "Infor LX 经典流程与离散混合制造 ERP 资源导航：BPCS 血统、LX 8.4 / 8.4.2、IBM i 平台、IDF 框架与 50+ 国家覆盖。"
---

# Infor LX（原 BPCS）

> Infor LX 是面向**流程制造与离散制造**的 IBM i 企业级 ERP，前身为 SSA Global 的 **BPCS**（Business Planning and Control System）。2006 年 Infor 收购 SSA Global 后纳入产品组合，现由 [Infor Compass](infor-compass.md) 长期维护，官方称在 **50+ 国家**被各类制造企业使用。

---

## 产品概述

| 项目 | 说明 |
|------|------|
| **产品类型** | 流程 + 离散混合制造 ERP |
| **前身** | **BPCS**（SSA Global） |
| **当前版本** | 官方产品页：**Infor LX 8.4**（可在 Infor Cloud 或本地）；同页亦称「最新版本 **8.4.2**」提供核心增强、扩展数据库与全球化现代化 |
| **平台** | **IBM i / IBM Power System**；内嵌 **Infor Development Framework (IDF)** |
| **部署** | 云（Infor Cloud）或本地，支持按自身节奏分批上云 |
| **覆盖** | 官方称 **50+ 国家**；多语言、多币种、多账簿、多时区 |
| **support 单元** | [Infor Compass](infor-compass.md)（官网 Compass Products → Manufacturing） |

**官方产品页**：[Infor LX](https://www.infor.com/products/lx)

## 收购沿革

| 时间 | 事件 | 依据 |
|------|------|------|
| **2006** | Infor 收购 **SSA Global**，获得 BPCS（后更名 Infor LX）与 **LN（原 Baan）** | [Infor 20 周年官方稿](https://www.infor.com/news/infor-celebrates-20-years-industry-first-industry-always)（"2006 – SSA acquisition delivers popular LN ERP (formerly Baan)"）；[MBA 智库](https://wiki.mbalib.com/wiki/Infor%E5%85%AC%E5%8F%B8) |
| **持续投入** | 官方声明「Infor is committed to ongoing investment in Infor LX」，并随 Infor OS / Infor Tech stack 持续增强 | [Infor LX 官方页](https://www.infor.com/products/lx) |

> ⚠️ BPCS 早期历史（如 SSA 1980s 起家、各版本编号）未在本轮官方页给出，本站不臆补；如需回溯请以 SSA/BPCS 历史档案与官方客户中心为准。

## 核心能力（官方口径）

| 领域 | 能力 |
|------|------|
| **制造模式** | MTS、MTO、CTO、ETO；流程制造含收率因子（yield factors）、效价（potency rates）、保质期（shelf life）、副产品/联产品（byproduct/coproduct） |
| **Source-to-Pay** | 报价、一揽子 PO、重复排程，PO 或 ASN 三单匹配 |
| **Prospect-to-Cash** | 按客户规格与批次限定销售；促销、交易基金、自开票、按消耗付款等高级定价 |
| **Design-to-Manufacture** | 工程变更控制、批次控制、序列号追溯 |
| **供应链** | 内嵌仓储管理、物流服务商与供应商协同、供应商管理库存（VMI） |
| **财务** | 多账簿、多日历、多会计科目表；高级日记账生成与内嵌分析 |
| **质量** | 质量规格与检验流程、自动监控、告警与仪表板 |

## 技术要点

- **IDF（Infor Development Framework）**：快速开发与扩展平台，支持发布透明，帮助 IT 团队淘汰遗留查询与定制报表（详见 [Infor XA](xa.md) 的 IDF 组件说明）
- **Infor Tech stack / Infor OS 集成**：文档管理、通知、工作流、嵌入式质量管理与分析
- **IBM i Power System**：官方强调稳定性、低管理开销、高安全性与零停机（zero downtime）

---

## 与站内其他 IBM i 产品的关系

| 产品 | 前身 | 定位差异 |
|------|------|----------|
| [Infor XA](xa.md) | IBM MAPICS | 纯离散制造 ERP，RPG/CL 传统更深 |
| **Infor LX** | SSA BPCS | **流程 + 离散混合**，配方/批次/保质期/副产品能力强 |
| [Infor System21](system21.md) | JBA / Geac | 制造 + 分销 + 服务，食品饮料/FMCG/设备服务见长 |

三者同属 Infor Compass 的 IBM i 产品线，且**共同以 IDF 为现代化扩展框架**（[IT Jungle 2022 采访报道](https://www.itjungle.com/2022/05/25/why-infors-idf-is-important-for-customer-innovation/)，采访 Infor 产品开发副总裁 Robert Russell）。

---

## 相关页面

- [Infor Compass](infor-compass.md) ｜ [Infor XA](xa.md) ｜ [Infor System21](system21.md)
- [Infor Fourth Shift（四班）](fourth-shift.md) ｜ [Infor VISUAL](visual.md)
- [CloudSuite 行业版映射](cloudsuite-map.md) ｜ [行业动态](../resources/news.md)

---

**最后更新**：2026-12-31
