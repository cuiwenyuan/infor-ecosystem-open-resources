---
title: "Infor 数据与自动化平台 - Infor 生态开放资源导航站"
description: "Infor Data Fabric / Data Lake / Process Intelligence / Process Mining / RPA / Ming.le 平台能力总览，含官方口径、客户成效数字与 Velocity Suite 的关系。"
---

# Infor 数据与自动化平台

> Infor 的横向平台能力（Infor Industry Cloud Platform / Infor OS）中，数据与自动化是两大支柱：**Data Fabric + Data Lake** 提供统一治理的数据底座，**Process Intelligence + Process Mining + RPA** 把洞察转成自动化动作。这些能力既内置于 CloudSuite，也作为 [Velocity Suite](velocity-suite.md) 的组成部分交付。

---

## 一、Infor Data Fabric / Data Lake

依据 [Infor Data Fabric 官方页](https://www.infor.com/platform/data-insights/data-fabric)：

| 项 | 官方说明 |
|----|----------|
| **定位** | AI 驱动的数据编织平台，连接并统一跨应用、系统与企业数据源，为 AI、分析与自动化提供可信底座 |
| **规模** | 官方称可管理 **PB 级（petabyte-scale）** 数据仓库 |
| **核心组件** | **Data Lake Compass**（RESTful 查询平台）、**Data Lake Atlas**（管理界面）、Infor Data Catalog、Metagraph、数据治理、集成数据安全 |
| **治理** | 数据变更经 steward 审批工作流；静态与传输加密依托 Infor OS 安全架构；内建行业数据模型与数据字典（语义治理） |
| **集成** | 与 [Infor ION](ion.md) 协同（ION ANYSQL 可将历史数据迁移至 Data Lake）；另有 [Data Fabric Stream Pipelines for Snowflake](https://www.infor.com/resources/data-fabric-stream-pipelines) |

> 官方客户引语：Miller Industries 联合 CEO Will Miller 称迁至 Infor Data Lake 降低了数据获取与存储复杂度。

## 二、Infor Process Intelligence / Process Mining

依据 [Infor Process Intelligence 官方页](https://www.infor.com/platform/data-insights/process-intelligence) 与 Velocity Suite 页：

| 组件 | 说明 |
|------|------|
| **Infor Process Mining** | 面向 Infor CloudSuite 的 AI 驱动流程挖掘，从 ERP 数据中识别模式、瓶颈与异常，以自然语言回答绩效问题，AI 代理实时标记偏差 |
| **Infor Process Viewer** | 流程可视化 |
| **Infor Process Modeler** | 流程建模 |

- 官方称内置**行业专属预建模型**，可在「数天而非数周」内获得流程洞察
- **官方客户成效**：HVAC 制造商 **Hercules** 用 Process Mining 改造 order-to-cash，收款提速 **50%**、现金流增长 **71%**；**Oberg Industries** 结合 CloudSuite 与 Process Intelligence 优化运营
- Process Mining 亦为 [Velocity Suite](velocity-suite.md) 六大组件之一

## 三、Infor RPA（机器人流程自动化）

依据 [Infor RPA 官方页](https://www.infor.com/platform/application-development/robotic-process-automation)：

- 以虚拟机器人 7×24 执行基于规则的重复流程（网页、邮件、文档、数据录入），用于合规检查、批量开票等
- **无代码拖拽式**构建 RPA 流程，并为 Infor CloudSuites 提供**预建流程（prebuilt flows）**
- 典型场景：数据录入、发票处理、合规核查、订单处理、客户开户、纸质单据数字化、与遗留系统交互
- **官方客户成效（Midwest Wheel，CloudSuite Distribution）**：每日 **500** 份签字纸质拣货单在 **5 分钟内**处理完成；客服解决提速 **95%**、员工效率提升 **95%**、**不到 7 天**实现价值
- Infor 被 **Nucleus Research RPA Technology Value Matrix 2026** 评为领导者（Velocity Suite 页引用）

## 四、Infor Ming.le® 与辅助能力

- **Ming.le®**：Infor 的社交协作与上下文内嵌沟通层，与 [ION](ion.md)、[Mongoose](mongoose.md)、Lawson/CloudSuite 应用协同（见 [All Products](https://www.infor.com/en/products) M 组）
- **AI for Citizen Data Scientists (Infor AI)** / **Augmented Intelligence Service (AI-as-a-Service)**：官方 All Products A 组列出的建模与增强智能服务
- **Infor Value+**：预建 AI 自动化目录，官方称通常 **<30 天**部署（见 Velocity Suite 页）

---

## 与 Velocity Suite / Infor OS 的关系

```
Infor OS / Industry Cloud Platform（底座）
  ├── Data Fabric + Data Lake（统一数据底座）
  ├── ION（集成中间件）
  ├── Process Intelligence + RPA + Ming.le（洞察与自动化）
  └── Velocity Suite（AI 加速器：Industry AI Agents / GenAI / Process Mining / Value+ / RPA / Claude Connector）
```

> 注意：Process Mining 与 RPA 既是平台能力，也直接列入 Velocity Suite 的「WHAT'S INCLUDED」清单；避免把它们理解为互斥的两套产品。

---

## 相关页面

- [Infor Velocity Suite](velocity-suite.md) ｜ [Infor OS](infor-os.md) ｜ [Infor ION](ion.md)
- [Infor Birst](birst.md) ｜ [Infor d/EPM](d-epm.md) ｜ [Infor Mongoose](mongoose.md)

---

**最后更新**：2026-12-31
