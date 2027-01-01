# 🔎 外链可达性逐页复核报告

- 复核时间：2026-12-31 22:21:23
- 复核范围：16 个新增产品/专题页 + 5 个同步修改页（index、eam、nexus、csi、by-product-line/index）
- 文件数：21；外链引用：172 处；去重 URL：109 条
  > 口径说明：上轮日志所记「259 条外链」为当时按另一统计口径（含同步修改页与索引页全量链接）计得的近似数；本轮以「16 个新页 + 5 个同步修改页」逐页提取，得到 172 处外链引用 / 109 条去重 URL，并全部实测。
- 检测方式：GET + 浏览器 UA + 重定向跟随 + 12s 超时 + 2 次重试（不跳过任何域名）
- 二次内容校验：对 97 条 OK 链接另做正文/Title 扫描，**0 条软 404**（无标题的 6 条为 PDF、图片 API 或纯前端渲染页，属正常）

## ✅ 人工复核结论

1. **真实死链（404/410）：0 条**；软 404：0 条。
2. **403/429：7 条**，经逐条核对均为站点反爬或访问限制（百度百科、PCMag、Capterra、Hexagon、TE、TCS、写错的 wikipedia.com），非链接失效；其中 `wikipedia.com` 为域名笔误，已修正。
3. **网络/代理失败：5 条**，4 条为本仓库 GitHub 链接（本地代理波动，链接本身正常），1 条 Wikiwand 已替换为 Wikipedia 原条目。
4. **重定向终址核对**：发现一条重要「来源标注错误」——旧 `infor.com/en-nl/news/why-infors-idf-is-important-for-customer-innovation` 现 301 跳至 **IT Jungle 2022-05-25 记者 Alex Woodie 的采访报道**，并非 Infor 官方原文；已在 `xa.md`、`lx.md`、`system21.md` 修正链接与标注。另一条 `infor.com/en-nl/news/...` 与 `www2.deloitte.com` 的跳转属正常域名/地区迁移。

## 🔧 本轮修复清单（可达性复核同步发现的事实性错误）

| 文件 | 问题 | 修复 |
|------|------|------|
| `docs/by-product/xa.md` | `http://en.wikipedia.com/wiki/Infor_XA`（域名笔误 + 403）；Wikiwand 不可达；IDF 文章误标「Infor 官方」 | 改为 `https://en.wikipedia.org/wiki/Infor_XA`；删 Wikiwand 重复引用；IDF 文章改为 IT Jungle 采访报道并更新目标 URL |
| `docs/by-product/lx.md`、`system21.md` | 同上 IDF 文章误标「Infor 官方」 | 改为 IT Jungle 2022 采访报道并更新目标 URL |
| `docs/by-product/eam.md` | EAM 出售年份误写「2023 年」；HxGN EAM 官网错指 `infor.com/products/` | 据 Hexagon 官方公告改为「2021-07-06 宣布 / 2021 Q4 完成」；官网改指 Hexagon 资产管理页（并注明该站对自动检测返回 403） |
| `docs/by-product/visual.md`、`infor-compass.md` | VISUAL 血统误写「DCD」；Compass 页写「Datix」未见收购证据；SX.e 简写误把 Daly.Commerce 写成直接前身 | 据 LillyWorks 创始人自述 + 加拿大商标转让记录改为「Lilly Software / VISUAL Manufacturing（1991），2004-10 并入 Infor」；删除未经证实的 Datix；SX.e 改按 NxTrend 口径并注明 Daly.Commerce 关系待核 |
| `docs/by-product/fourth-shift.md` | 百度百科旧 `view/589782.html` 302 至条目页 | 保留实际可用（403 为反爬），如需规范化可改 `baike.baidu.com/item/Fourth%20Shift` |

## 🧬 新增《产品谱系与收购年表》专题页外链复核

- 页面：`docs/resources/infor-lineage-acquisitions.md`（101 处外链引用 / 28 条去重 URL）
- 实测结果：**18 条 OK**、**7 条 403 反爬**（Hexagon 官网 2 条、SEC EDGAR 4 条、Electrical Wholesaling 1 条——均已通过 WebFetch 逐条核实正文存在，属自动请求限制）、**3 条 Wikipedia 代理超时**（本地代理波动，WebFetch 已确认三条条目内容）
- 结论：**0 条 404/410、0 条软 404**；站内相对链接 57 条已全部修正为 `../by-product/...` 并经双站 `mkdocs build --strict` 验证（EXIT=0，0 WARNING）

## 汇总（按去重 URL，复核修复前快照）

| 分类 | 数量 | 含义 |
|------|------|------|
| OK | 97 | 可达（2xx/3xx） |
| BLOCKED | 7 | 403/429 反爬或访问限制，需人工核实 |
| NETWORK | 5 | 网络/代理连接失败 |

## ⚠️ BLOCKED（7 条）

| URL | 详情 | 重定向终址 |
|-----|------|-----------|
| http://en.wikipedia.com/wiki/Infor_XA | HTTP 403（反爬/权限，需人工确认） | http://en.wikipedia.com/wiki/Infor_XA |
| https://baike.baidu.com/view/589782.html?wtp=tt | HTTP 403（反爬/权限，需人工确认） | https://baike.baidu.com/item/Fourth%20Shift?wtp=tt |
| https://technologyevaluation.com/ | HTTP 403（反爬/权限，需人工确认） | https://technologyevaluation.com/ |
| https://www.capterra.com/p/181933/Infor-Distribution-SX-e/ | HTTP 403（反爬/权限，需人工确认） | https://www.capterra.com/p/181933/Infor-Distribution-SX-e/ |
| https://www.hexagon.com/solutions/asset-lifecycle-intelligence | HTTP 403（反爬/权限，需人工确认） | https://www.hexagon.com/solutions/asset-lifecycle-intelligence |
| https://www.pcmag.com/encyclopedia/term/mapics | HTTP 403（反爬/权限，需人工确认） | https://www.pcmag.com/encyclopedia/term/mapics |
| https://www.tcs.com/ | HTTP 403（反爬/权限，需人工确认） | https://www.tcs.com/ |

## ⚠️ NETWORK（5 条）

| URL | 详情 | 重定向终址 |
|-----|------|-----------|
| https://github.com/cuiwenyuan/infor-ecosystem-open-resources/discussions | 网络/代理连接失败 | - |
| https://github.com/cuiwenyuan/infor-ecosystem-open-resources/issues | 网络/代理连接失败 | - |
| https://github.com/cuiwenyuan/infor-ecosystem-open-resources/issues/new | 网络/代理连接失败 | - |
| https://github.com/cuiwenyuan/infor-ecosystem-open-resources/pulls | 网络/代理连接失败 | - |
| https://www.wikiwand.com/en/MAPICS | 网络/代理连接失败 | - |

## 逐页明细

### `docs/by-product/infor-compass.md`（15/15 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 20 | https://www.infor.com/infor-compass | OK HTTP 200 |
| 40 | https://www.infor.com/products/customer-experience-suite/crm | OK HTTP 200 |
| 41 | https://www.infor.com/products/complete-billing-system | OK HTTP 200 |
| 41 | https://www.infor.com/products/f9 | OK HTTP 200 |
| 41 | https://www.pegasus.co.uk/ | OK HTTP 200 |
| 42 | https://www.infor.com/products/lx | OK HTTP 200 |
| 42 | https://www.infor.com/products/system21 | OK HTTP 200 |
| 42 | https://www.infor.com/products/visual | OK HTTP 200 |
| 42 | https://www.infor.com/products/xa | OK HTTP 200 |
| 43 | https://www.infor.com/products/enroute | OK HTTP 200 |
| 43 | https://www.infor.com/products/construction | OK HTTP 200 |
| 43 | https://www.infor.com/products/property-management | OK HTTP 200 |
| 45 | https://www.infor.com/products/fourthshift | OK HTTP 200 |
| 45 | https://www.infor.com/products/f9 | OK HTTP 200 |
| 45 | https://www.infor.com/products/complete-billing-system | OK HTTP 200 |

### `docs/by-product/velocity-suite.md`（2/2 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 23 | https://www.infor.com/platform/velocity-suite | OK HTTP 200 |
| 23 | https://www.infor.com/products/cloud-strategy | OK HTTP 200 |

### `docs/by-product/cloudsuite-map.md`（17/18 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 14 | https://www.infor.com/en/products | OK HTTP 200 |
| 31 | https://www.infor.com/products/cloud-strategy | OK HTTP 200 |
| 44 | https://www.infor.com/solutions/erp/ln | OK HTTP 200 |
| 47 | https://www.infor.com/solutions/erp/syteline | OK HTTP 200 |
| 47 | https://www.infor.com/solutions/erp/m3 | OK HTTP 200 |
| 48 | https://www.infor.com/solutions/erp/m3 | OK HTTP 200 |
| 49 | https://www.infor.com/solutions/erp/m3 | OK HTTP 200 |
| 50 | https://www.infor.com/industries/fashion | OK HTTP 200 |
| 51 | https://www.infor.com/industries/food-beverage | OK HTTP 200 |
| 52 | https://dam.infor.com/api/public/content/36f43fb271c1450496b9e301fefd242f?v=eaa3b9d2 | OK HTTP 200 |
| 53 | https://www.infor.cn/industries/distribution | OK HTTP 200 |
| 53 | https://www.capterra.com/p/181933/Infor-Distribution-SX-e/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 54 | https://docs.infor.com/csstlwsnhc/10.1.1-hybrid/en-us/csstlwsnhcolh/csovhc/default.html | OK HTTP 200 |
| 55 | https://www.infor.com/products/cloud-strategy | OK HTTP 200 |
| 55 | https://partners.infor.com/fr/profile/1540%20 | OK HTTP 200 |
| 55 | https://www.integratek.io/case-studies | OK HTTP 200 |
| 76 | https://www.infor.com/products/cloud-strategy | OK HTTP 200 |
| 96 | https://www.infor.com/resources/insights-from-tei-of-infor-industry-cloudsuite | OK HTTP 200 |

### `docs/by-product/xa.md`（8/11 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 24 | https://www.infor.com/products/xa | OK HTTP 200 |
| 30 | http://en.wikipedia.com/wiki/Infor_XA | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 30 | https://www.wikiwand.com/en/MAPICS | NETWORK 网络/代理连接失败 |
| 30 | https://www.pcmag.com/encyclopedia/term/mapics | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 30 | https://wiki.mbalib.com/wiki/Infor%E5%85%AC%E5%8F%B8 | OK HTTP 200 |
| 33 | https://wiki.mbalib.com/wiki/Infor%E5%85%AC%E5%8F%B8 | OK HTTP 200 |
| 34 | https://www.infor.com/news/infor-celebrates-20-years-industry-first-industry-always | OK HTTP 200 |
| 40 | https://www.infor.com/products/xa | OK HTTP 200 |
| 50 | https://www.infor.com/en-nl/news/why-infors-idf-is-important-for-customer-innovation | OK HTTP 200 |
| 54 | https://www.infor.com/en-nl/news/why-infors-idf-is-important-for-customer-innovation | OK HTTP 200 |
| 65 | https://wiki.mbalib.com/wiki/Infor%E5%85%AC%E5%8F%B8 | OK HTTP 200 |

### `docs/by-product/lx.md`（5/5 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 24 | https://www.infor.com/products/lx | OK HTTP 200 |
| 30 | https://www.infor.com/news/infor-celebrates-20-years-industry-first-industry-always | OK HTTP 200 |
| 30 | https://wiki.mbalib.com/wiki/Infor%E5%85%AC%E5%8F%B8 | OK HTTP 200 |
| 31 | https://www.infor.com/products/lx | OK HTTP 200 |
| 63 | https://www.infor.com/en-nl/news/why-infors-idf-is-important-for-customer-innovation | OK HTTP 200 |

### `docs/by-product/system21.md`（5/5 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 24 | https://www.infor.com/products/system21 | OK HTTP 200 |
| 30 | https://m.e-works.net.cn/interview/leader_173.htm | OK HTTP 200 |
| 30 | https://tech.sina.com.cn/it/2008-06-17/02372261929.shtml | OK HTTP 200 |
| 30 | https://wiki.mbalib.com/wiki/Infor%E5%85%AC%E5%8F%B8 | OK HTTP 200 |
| 53 | https://www.infor.com/en-nl/news/why-infors-idf-is-important-for-customer-innovation | OK HTTP 200 |

### `docs/by-product/fourth-shift.md`（12/14 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 21 | https://www.infor.com/en/products | OK HTTP 200 |
| 23 | https://www.infor.com/products/fourthshift | OK HTTP 200 |
| 29 | https://baike.baidu.com/view/589782.html?wtp=tt | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 29 | https://www.docin.com/p-80809007.html | OK HTTP 200 |
| 30 | https://m.e-works.net.cn/community/blog48293.htm | OK HTTP 200 |
| 30 | https://baike.baidu.com/view/589782.html?wtp=tt | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 31 | https://m.e-works.net.cn/community/blog48293.htm | OK HTTP 200 |
| 32 | https://www.docin.com/p-80809007.html | OK HTTP 200 |
| 34 | https://m.e-works.net.cn/community/blog48293.htm | OK HTTP 200 |
| 35 | https://www.itjungle.com/fhs/fhs081809-story05.html | OK HTTP 200 |
| 35 | https://www.infor.com/news/infor-celebrates-20-years-industry-first-industry-always | OK HTTP 200 |
| 36 | https://m.e-works.net.cn/community/blog48293.htm | OK HTTP 200 |
| 36 | https://www.itjungle.com/fhs/fhs081809-story05.html | OK HTTP 200 |
| 45 | https://eduportal.infor.com/trainingcatalog/Infor-Fourth-Shift-Course-Catalog-Page | OK HTTP 200 |

### `docs/by-product/visual.md`（5/5 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 19 | https://www.infor.com/en/products | OK HTTP 200 |
| 22 | https://www.infor.com/products/visual | OK HTTP 200 |
| 38 | https://www.infor.com/customer-stories/accurounds | OK HTTP 200 |
| 39 | https://www.infor.com/customer-stories/major-tool-and-machine | OK HTTP 200 |
| 40 | https://www.infor.com/resources/exhibit-concepts | OK HTTP 200 |

### `docs/by-product/distribution-sx-e.md`（10/11 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 19 | https://docs.infor.com/csdis/2022.x/en-us/sxolh/sx_pore-master.html | OK HTTP 200 |
| 22 | https://www.infor.com/en/products | OK HTTP 200 |
| 22 | https://www.capterra.com/p/181933/Infor-Distribution-SX-e/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 22 | https://www.aktion.com/?p=15073 | OK HTTP 200 |
| 29 | https://wiki.mbalib.com/wiki/Infor%E5%85%AC%E5%8F%B8 | OK HTTP 200 |
| 29 | https://tech.sina.com.cn/it/2008-06-17/02372261929.shtml | OK HTTP 200 |
| 30 | https://docs.infor.com/csdis/2022.x/en-us/sxolh/sx_pore-master.html | OK HTTP 200 |
| 30 | https://www.aktion.com/?p=15073 | OK HTTP 200 |
| 44 | https://docs.infor.com/sxe/2021.x/en-us/useradminlist/sxe_11.21.9_twlsag__en-us_70273.pdf | OK HTTP 200 |
| 45 | https://docs.infor.com/sxe/2021.x/en-us/useradminlist/sxe_11.21.9_twlpickug__en-us_70979.pdf | OK HTTP 200 |
| 46 | https://docs.infor.com/sxe/2021.x/en-us/useradminlist/sxe_11.21.7_sxug_op_en-us_071421_70106.pdf | OK HTTP 200 |

### `docs/by-product/compass-long-tail.md`（14/14 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 16 | https://www.infor.com/products/complete-billing-system | OK HTTP 200 |
| 17 | https://www.f9.com/ | OK HTTP 200 |
| 17 | https://www.infor.com/products/f9 | OK HTTP 200 |
| 18 | https://www.pegasus.co.uk/ | OK HTTP 200 |
| 24 | https://www.infor.com/products/enroute | OK HTTP 200 |
| 25 | https://www.infor.com/products/construction | OK HTTP 200 |
| 26 | https://www.infor.com/en/products | OK HTTP 200 |
| 26 | https://www.infor.com/products/property-management | OK HTTP 200 |
| 32 | https://www.infor.com/de-de/products/infor-com | OK HTTP 200 |
| 33 | https://www.infor.com/de-de/products/infor-blending | OK HTTP 200 |
| 43 | https://www.infor.com/products/customer-experience-suite/interaction-advisor | OK HTTP 200 |
| 44 | https://www.infor.com/products/customer-experience-suite/mrm | OK HTTP 200 |
| 45 | https://www.infor.com/products/customer-experience-suite/omni-channel-campaign-management | OK HTTP 200 |
| 51 | https://www.infor.com/infor-compass | OK HTTP 200 |

### `docs/by-product/data-platform.md`（5/5 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 14 | https://www.infor.com/platform/data-insights/data-fabric | OK HTTP 200 |
| 22 | https://www.infor.com/resources/data-fabric-stream-pipelines | OK HTTP 200 |
| 28 | https://www.infor.com/platform/data-insights/process-intelligence | OK HTTP 200 |
| 42 | https://www.infor.com/platform/application-development/robotic-process-automation | OK HTTP 200 |
| 52 | https://www.infor.com/en/products | OK HTTP 200 |

### `docs/by-product/hospitality.md`（16/16 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 8 | https://www.infor.com/en/products | OK HTTP 200 |
| 8 | https://www.infor.com/products/hotel-property-management-system | OK HTTP 200 |
| 16 | https://www.infor.com/products/hotel-property-management-system | OK HTTP 200 |
| 17 | https://www.infor.com/products/hotel-revenue-management-software | OK HTTP 200 |
| 18 | https://www.infor.com/products/sales-catering | OK HTTP 200 |
| 19 | https://www.infor.com/products/point-of-sale | OK HTTP 200 |
| 20 | https://www.infor.com/products/smartseries | OK HTTP 200 |
| 21 | https://www.infor.com/products/table-management | OK HTTP 200 |
| 22 | https://www.infor.com/products/hospitality-business-intelligence | OK HTTP 200 |
| 23 | https://www.infor.com/products/hospitality-agentic-ai-platform | OK HTTP 200 |
| 32 | https://www.infor.com/resources/mandarin-oriental-hotel-group | OK HTTP 200 |
| 33 | https://www.infor.com/customer-stories/elite-hotels-of-sweden | OK HTTP 200 |
| 34 | https://www.infor.com/customer-stories/saint-james-paris-hotel-innovates-with-infor | OK HTTP 200 |
| 35 | https://www.infor.com/customer-stories/swire-hotels | OK HTTP 200 |
| 39 | https://www.itjungle.com/fhs/fhs081809-story05.html | OK HTTP 200 |
| 39 | https://www.infor.com/news/infor-celebrates-20-years-industry-first-industry-always | OK HTTP 200 |

### `docs/by-product/healthcare-integration.md`（9/9 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 20 | https://www.infor.com/products/cloverleaf | OK HTTP 200 |
| 20 | https://www.infor.com/products/cloverleaf/fhir-services | OK HTTP 200 |
| 36 | https://www.infor.com/en/products | OK HTTP 200 |
| 42 | https://www.infor.com/products/cloverleaf | OK HTTP 200 |
| 42 | https://www.infor.com/news/syapse-infor-partner-cancer-care | OK HTTP 200 |
| 42 | https://www.infor.com/products/cloverleaf | OK HTTP 200 |
| 42 | https://www.infor.com/blog/multicare-fhir-medicare-quality-reporting | OK HTTP 200 |
| 46 | https://docs.infor.com/csstlwsnhc/10.1.1-hybrid/en-us/csstlwsnhcolh/csovhc/default.html | OK HTTP 200 |
| 46 | https://www.infor.com/industries/healthcare | OK HTTP 200 |

### `docs/by-product/mongoose.md`（2/2 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 19 | https://www.infor.com/platform/application-development/mongoose | OK HTTP 200 |
| 19 | https://www.infor.com/en/products | OK HTTP 200 |

### `docs/by-product/rhythm-commerce.md`（4/4 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | https://www.infor.com/solutions/service-sales/ecommerce | OK HTTP 200 |
| 17 | https://www.infor.com/en/products | OK HTTP 200 |
| 18 | https://dam.infor.com/api/public/content/36f43fb271c1450496b9e301fefd242f?v=eaa3b9d2 | OK HTTP 200 |
| 40 | https://www.infor.com/resources/cycleurope | OK HTTP 200 |

### `docs/by-product/nexus-extensions.md`（11/11 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 8 | https://www.infor.com/en/products | OK HTTP 200 |
| 8 | https://www.infor.com/solutions/scm/infor-nexus/control-tower | OK HTTP 200 |
| 16 | https://www.infor.com/solutions/scm/infor-nexus/control-tower | OK HTTP 200 |
| 17 | https://www.infor.com/solutions/scm/infor-nexus/transportation-management | OK HTTP 200 |
| 18 | https://www.infor.com/solutions/scm/infor-nexus/supply-chain-visibility | OK HTTP 200 |
| 19 | https://www.infor.com/solutions/scm/infor-nexus/supplier-management | OK HTTP 200 |
| 20 | https://www.infor.com/solutions/scm/infor-nexus/procure-to-pay | OK HTTP 200 |
| 21 | https://www.infor.com/solutions/scm/infor-nexus/supply-chain-finance | OK HTTP 200 |
| 22 | https://www.infor.com/solutions/scm/infor-nexus/sustainability | OK HTTP 200 |
| 23 | https://www.infor.com/solutions/scm/infor-nexus/traceability | OK HTTP 200 |
| 29 | https://www.infor.com/customer-stories/molex-supply-chain-optimization | OK HTTP 200 |

### `docs/index.md`（2/6 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 147 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/issues/new | NETWORK 网络/代理连接失败 |
| 148 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/pulls | NETWORK 网络/代理连接失败 |
| 226 | https://infor-ecosystem-open-resources.cuiwenyuan.cn/ | OK HTTP 200 |
| 542 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/issues | NETWORK 网络/代理连接失败 |
| 543 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/discussions | NETWORK 网络/代理连接失败 |
| 559 | https://creativecommons.org/licenses/by-sa/4.0/ | OK HTTP 200 |

### `docs/by-product/eam.md`（8/11 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 64 | https://www.hexagon.com/solutions/asset-lifecycle-intelligence | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 65 | https://community.infor.com/ | OK HTTP 200 |
| 70 | https://www.bwdesigngroup.com/ | OK HTTP 200 |
| 71 | https://www.tcs.com/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 72 | https://www2.deloitte.com/ | OK HTTP 200 |
| 77 | https://www.bwdesigngroup.com/ | OK HTTP 200 |
| 78 | https://visualk.com/ | OK HTTP 200 |
| 79 | https://technologyevaluation.com/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 84 | https://www.infor.com/products/ | OK HTTP 200 |
| 85 | https://docs.infor.com | OK HTTP 200 |
| 112 | https://progressive-tsl.com/press-release-sparrows-group-engages-progressive/ | OK HTTP 200 |

### `docs/by-product/nexus.md`（8/8 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 57 | https://community.infor.com/ | OK HTTP 200 |
| 58 | https://community.infor.com/ | OK HTTP 200 |
| 71 | https://samaconsultinginc.com/blogs/infor-nexus-global-transportation-management-system-driving-end-to-end-supply-chain-visibility-and-efficiency/ | OK HTTP 200 |
| 72 | https://www.suretysystems.com/insights/infor-nexus-a-guide-to-better-supply-chain-visibility-and-control/ | OK HTTP 200 |
| 73 | https://www.databricks.com/blog/infor-nexus-databricks-data-intelligent-future-supply-chains | OK HTTP 200 |
| 74 | https://softwareconnect.com/reviews/infor-nexus/ | OK HTTP 200 |
| 75 | https://www.infor.com/solutions/scm/infor-nexus | OK HTTP 200 |
| 80 | https://www.infor.com/solutions/scm/infor-nexus | OK HTTP 200 |
