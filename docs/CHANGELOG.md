# Changelog

本页面记录 Infor 生态开放资源导航站的重大更新。

## 2026-12-31
- **新增独立专题页《Infor 产品谱系与收购年表》（`resources/infor-lineage-acquisitions.md`）**：A/B/C 三级证据整理 2002–2026 收购与剥离年表、mermaid 产品谱系主干图、18 条产品逐条溯源表、10 条易混点纠错与分级来源清单；同步导航与首页入口
- **外链可达性逐页复核（`link_audit_2026-12-31.md`）**：16 个新增页 + 5 个同步页共 172 处外链引用 / 109 条去重 URL，GET + 浏览器 UA + 内容校验，**0 条 404/410、0 条软 404**；7 条 403 与 5 条网络失败逐条确认为反爬或代理波动
  - 同步事实纠错：`xa.md` wikipedia.com 域名笔误；`xa.md`/`lx.md`/`system21.md` 把 IT Jungle 采访报道误标「Infor 官方」；`eam.md` EAM 出售年份 2023 → 2021-07 宣布 / Q4 完成并修 HxGN EAM 官网；`visual.md`/`infor-compass.md` VISUAL 血统改 Lilly Software（非 DCD）、删除未证实的 Datix 与 Daly.Commerce 直接前身简写；`ln.md` Baan 被 Invensys 收购改 2000-06（1998 为财务丑闻）
- **全站外链基线巡检（`link_audit_all_2026-12-31.md`）**：196 个文件 / 1,412 处外链引用 / 730 条去重 URL；27 条 404 中 8 条为 URL 模板占位、19 条为真实失效。本轮修复 2 条与本轮内容相关的真 404（Infor Claude 官方博客迁至 `/en-gb/blog/infor-anthropic-for-manufacturing-operations`，`ln-ai-agents-mcp.md`/`news.md`/`release-notes.md` 同步；SeedOps GLND 活动页下线，`news.md` 标注失效不计为可核实依据）；其余 17 条历史页 404 留作下一轮治理
- **产品库全量扩充（21 → 37 页，新增 16 页）**：依据 Infor 官方 All Products / Compass / Velocity Suite / CloudSuite / 各经典产品页逐条核实后落盘
  - **总览 3 页**：`cloudsuite-map.md`（12 个 CloudSuite 与底层 ERP 映射，逐条标 A/B/C 证据级别与「Prophet 21 属 Epicor」「SunSystems 独立」等易混点）、`velocity-suite.md`（六大官方组件、flat-fee、客户成效）、`infor-compass.md`（3,000+ 员工 / 26,000+ 客户 / 150+ 产品；官网 17 项代表清单与 150+ 全集口径区分）
  - **经典产品 5 页**：`xa.md` / `lx.md` / `system21.md` / `fourth-shift.md` / `visual.md`，收购链、当前版本（LX 8.4/8.4.2、System21 3.2、Fourth Shift 8.00C）、IDF 框架与第三方数字分别标注来源；对 MAPICS 1977/1978、四班 1982/1984 与 1987/1989 入华等冲突口径并列两说，不武断取舍
  - **长尾/行业/平台 8 页**：`distribution-sx-e.md` / `compass-long-tail.md` / `data-platform.md` / `hospitality.md` / `healthcare-integration.md` / `mongoose.md` / `rhythm-commerce.md` / `nexus-extensions.md`
  - **同步与修正**：`mkdocs.yml` 导航改 4 组、`index.md` 首页产品表 10 → 37 全量分组；修正 `csi.md` 与 `products/by-product-line/index.md` 中 SyteLine/MAPICS 谱系简写；修 `eam.md` 的 `javascript:void(0)` 占位坏链并补 Sparrows Group 2026-12-03 迁云节点；`nexus.md` 加扩展页交叉引用；双站 `--strict` 构建验证

## 2026-12-30
- **行业动态页（`resources/news.md`）补入 12 月近 30 天全部可核实 Infor 内容**
  - **「存量客户持续投入」节扩为三家**：新增「沈阳中外运物流有限公司（Infor WMS）」子节，收录 2026-12「2027年INFOR系统新功能升级采购项目」（12-14 询比 / 12-17 候选 / 12-20 结果，中选雁展科技〔深圳〕有限公司，3 年期按人天计价）与「2027年信息部infor运维服务采购项目」（12-21 / 12-24 / 12-25，3 年期）两单；由 2024-05-24 同主体公告坐实系统为「中外运供应链 WMS 系统服务平台」，明确为存量 Infor WMS 升级/运维而非新签 ERP；与三花、格力并列，并更新「为什么公开信息这么少」第 4 点
  - **新增「🌎 2026 年 12 月全球客户案例与生态动态（近 30 天）」节**：7 条逐字段（标题/日期/来源链接/客户项目/类型/一句话摘要/可核实性）——Sparrows Group（12-03，HxGN EAM 原 Infor EAM 迁云 + Infor OS，400+ 用户）、Eagle Foods（12-09，BI 中文全文 + Infor 官方案例页，预测准确率 +20–25%）、Oglaend System（SeedOps 记 12-04，官方页无日期）、Infor × Wholesail（11-17 官宣 / 12-02 ERP Today）、Suppli × Infor CSD（12-01）、Nagarro × Infor 北美合作扩大（12-17）、Thai Fine Sinter（官方无日期，第三方标 12-03）；另记 GLND System Group 旁证
  - **大事件时间线补 8 行**（11-17 ~ 12-17）；「新客户落地与成效」附注补 Oglaend System 等；「国内公众号如何解读 Infor AI」更新近 30 天检索结论
  - **干扰项清单扩充**：广东亿富智能装备（INFOR 砂磨机 12 月 3 条）、`中创应用服务器软件 InforSuite AS`（山东公安厅 / 质检院中标，国产中间件）、`华天软件 InforCenter PLM`、无日期官方案例页与产品/战略解读，均标注排除理由；最后更新改 2026-12-30

## 2026-11-30
- **深化专题页 Claude 连接器章节**（`resources/ln-ai-agents-mcp.md`）：依据 Infor 官方连接器产品页与官方博客，把「后续动态」扩写为 4 小节（与本页既有口径逐条对照表、三角色端到端场景、Claude→MCP server→Industry AI 读写时序图、定位与边界）；来源清单增至 15 条
- **锚点修复**：为被交叉引用的 4 个中文标题补显式锚点（`#mcp-impl` / `#auth-remains` / `#governance` / `#open-vs-control`），避免 MkDocs 中文标题 slug 压扁导致断链；双站 `--strict` 构建 0 断链
- **行业动态页（`resources/news.md`）补入 2 条海外 LN 项目线索 + 国内公众号观察**：Relyans Max（Project Pegasus / 实施伙伴 TSnT / 客户原帖披露计划 2026-11-01 go-live，是否如期待确认）、Particle Measuring Systems（2026-10-20 招聘信息：以 LN 替换 IFS ERP，目标 2027-07 上线，含 12 类第三方集成），均标注第三方来源 / 非官宣口径；新增「🌍 海外 Infor LN 项目新线索」「📱 国内公众号如何解读 Infor AI」两节，收录凡泰 FinAIOS / Fino AI 实验室 11-17 与 zodioo 11-13 的场景解读，明确非客户签约新闻；主时间线补 10-16 / 10-20 两行
- **新增「存量客户持续投入：三花控股集团与格力电器」节**（`resources/news.md`）
  - 三花：收录 4 条独立来源（萧山人才网 2026-11-07 招 Infor LN ERP 开发实施专家〔LSOA/BDF、30–40k〕、机电之家招聘 2026-09-19 招 INFOR LN 实施顾问〔高级〕〔Factory Track / WMS 集成、墨西哥/东南亚驻场 3–6 个月〕、猎聘墨西哥 Infor LN 10.8 系统管理员〔OA/WMS/MES/财务集成、4GL/Baan、ION〕、三花官网北美 WMS 2024-01-01 上线且「与 Infor LN 相衔接」），标注招聘信息 ≠ 项目官宣；明确区分三花控股集团（Infor LN，墨西哥海外基地）与三花智控 002050（用友 U9C ERP）主体口径，避免混写
  - 格力：收录 4 条来源（Infor 中国公众号 2023-08-18 发布的华南峰会速览，客户代表吴志伟原话「格力电工 ERP 试点项目在 Infor LN 10.7 新环境下实施」含 7 模块与电工 4 地标准化；格力电工官网四大生产基地〔珠海/马鞍山/眉山/南京〕交叉印证「4 地」；BeBee 巴西 Manaus 格力子公司招 Infor LN CE 专家的搜索快照〔页面已过期，谨慎引用〕；Baan 历史客户名单的第三方叙述）。明确试点范围仅限全资子公司格力电工、2023 年历史存量证据非 2026 新动态，不写成全集团上线

## 2026-11-25
- **同步 Infor × Anthropic 合作「Infor Industry AI for Claude」（2026-11-12 官宣）**：专题页（`ln-ai-agents-mcp.md`）新增「后续动态：Claude 连接器」章节（`#claude-connector` 锚点），行业动态 / 版本动态 / Infor OS 页同步更新，含首批 3 角色（生产计划员 / 采购员 / 客服代表）、MCP 双向读写、逐次批准治理、Velocity Suite 定位，以及「官方未点名 LN、公开配置指南以 M3 为例」的中立口径；术语表与来源清单同步扩充

## 2026-11-12
- **新增「Infor LN AI 智能体架构」专题页（`resources/ln-ai-agents-mcp.md`）**：围绕 Infor LN 经 MCP 暴露 6,000+ OData API、100+ 单体智能体收敛为 12 个 domain agents 两个关键数字，完整拆解 MCP（ION API Gateway 转 MCP server、读走 OData REST / 写走 ION BOD）、A2A 协议（连 Copilot / ServiceNow、垂直 vs 水平轴）、12 个领域智能体矩阵与分销 7 类业务 agent、治理与安全、汽车行业缺料检查端到端流程、Pexon 技术深潜、Infor vs SAP 开放/控制格局；含 4 张 mermaid 图、术语表与 11 条来源；`mkdocs.yml` 新增「学习中心 → Infor LN AI 智能体架构」导航，并与 `release-notes.md` / `infor-os.md` / `ln.md` 交叉引用
- **行业动态页（`resources/news.md`）新增「2026 年 11 月生态速览」章节**：Gartner 2026 云 ERP 魔力象限（11-02 报告 / 11-06 官宣连续第 6 年 Leader）、2030 两条预测、ERX 术语溯源、2026.10 三条产品线 AI 落地细节、瓦努阿图政府签约、商业与生态侧信号，全部附来源链接
- **修正分析师认可表**：Cloud ERP MQ 由「2025 连续第 5 年」更新为「2026 连续第 6 年」，新增 2026 Critical Capabilities「2 个 Use Cases 得分最高」，补齐 WMS / WFM 公告日期与 Gartner 免责声明
- **主时间线补 6 行**：11-02 Gartner MQ、11-03 瓦努阿图签约、11-04 三条产品线详解、11-06 连续第 6 年 Leader，以及 10-27 之后的排序整理
- **版本动态页（`resources/release-notes.md`）补 2026-11-04 官方博客细节**：Automotive / Distribution / CPQ 能力表，MCP 6,000+ OData API、100+ → 12 domain agents、A2A 协议、100+ 新增 API 等架构数字，并加可用性中立提示
- **口径与去重**：标注 ERX 早在 2026-07 已提出、AI「发布」不等于「可启用」、中国区 11 月无新增本土客户官宣；剔除亿富智能装备与英富曼等同名干扰项

## 2026-11-11
- **新增「2026 中国区新客户与新项目」双平台图文物料**（`xiaohongshu-draft/2026-11-11-cn-2026-projects/`）：9 张 1080×1440（3:4）品牌红图文，附 `note.md` 文案方案与 `copy.txt` 纯文本发布稿
- 内容取自行业动态页同题专题，覆盖 4 家本土新客户、2 个海外交付节点、1 个跨年度项目与 2 个组织信号，全部标注来源与引用口径
- 双平台适配：小红书 01–08（不投放二维码页）、微信小绿书 01–09（第 9 张为**双入口**：国内镜像站与 GitHub Pages 各配 360px 独立二维码 + 完整网址，ECC-H 高容错、49 模块，并注明国内访问更快）
- 合规校验：标题 19 字符、小红书正文 881 字符、微信描述 962 字符，均在平台限制内；全文无旧站名简称

## 2026-11-10
- **「行业动态」新增「2026 中国区新客户与新项目」专题**（`resources/news.md`）：以时间线 + 分类展开的方式，补齐 Infor 中国区 2026 年可公开核实的新签、启动与上线项目，全部附来源链接
- 收录 **4 个中国本土新客户**：中秦兴龙工业集团（2026-03-04 启动）、苏州英赛斯（04-01 启动，计划下半年上线）、易开迪 EKT（04-13 启动）、德生堂壹壹壹智慧云仓（07-25 投运，Infor WMS）
- 收录 **2 个中国实施商交付的海外项目**：Toyo 东南亚工厂（03-13 启动）与美国工厂（07-01 Go-Live）
- 收录 **1 个跨年度延续项目**：凯斯纽荷兰 CNH（2025-10-31 签约，ERP + WMS 三地仓库，2026 推进）
- 补充 **中国区组织侧变化**：2026-02-04 APJ 领导层调整（大中华区并入 SENA）、2026-08-21 恩富软件（中国）法定代表人变更；并说明 CloudSuite 无中国大陆 Region 带来的 PIPL 数据驻留约束
- 明确标注信息来源与局限：中国区官方新闻稿缺位、动态多由实施伙伴发布、"公开可见 ≠ 全部签约"，并对 Toyo 主体存疑、中秦兴龙未披露产品版本等给出引用口径建议

## 2026-11-07
- **国内镜像站 `infor-ecosystem-open-resources.cuiwenyuan.cn` 正式上线**：GitHub Actions 新增 `deploy-cn` job，与 GitHub Pages 的 `deploy` job 并行、失败隔离；`push main` 一次触发双站自动更新
- 新增 `mkdocs.cn.yml`（`INHERIT` 主配置 + 独立 `site_url`），主 `mkdocs.yml` 零改动；canonical / `sitemap.xml` / JSON-LD 按 `.cn` 域名生成（实测 178 条全为 `.cn`，0 条 github.io）
- **国内访问优化**：国内站改用自托管 Roboto / Roboto Mono woff2 与本地 Mermaid，页面零境外前端请求；GitHub Pages 站维持 Google Fonts 与 unpkg mermaid，外观不变
- 补齐第三方许可文件：Roboto / Roboto Mono（SIL OFL 1.1）、Mermaid（MIT）
- 修复首次 Actions 报错 `Input required and not supplied: server`：新增 `Check FTP secrets` 自检步骤，Secrets 缺失时跳过上传并输出中文 warning 与 Job Summary；`DEPLOY.md` 补常见报错排查章节
- **上线验收全项通过**：首页 HTTP 200、约 0.10s（GitHub Pages 同期 0.90~7.06s）；字体 / mermaid / 23 个 LN Session 分片 / 二维码图均可访问；GitHub 站 Google Fonts 原样保留
- 仓库文档同步：`README.md` v6.1、`DEPLOY.md` 上线验收结果、`docs/index.md` 项目动态、`TODO.md`
- 新增微信贴图物料 `wechat-draft/2026-11-07-cn-mirror-launch/`：9 张 3:4 图 + `note.md` + `copy.txt`，围绕国内镜像站上线，含实测速度对比、双站架构图、两站差异表与 7 项验收清单；第 9 张二维码指向国内站首页，沿用既有品牌红视觉与库名口径

## 2026-11-05
- **`resources/ln-sessions.md` v2 大升级**：Session 由 1,299 条扩至 **12,125 条**（23 包 / 208 模块组，约 9.3 倍）；合并 10.8 / 2024.x Cloud / 2025.x Cloud 官方 Sitemap 全量 + 10.7 zh-cn 联机帮助采集，中文描述 10,626 条
- 新增「文档版本」切换：10.6 / 10.7 / 10.8 / 2024.x Cloud / 2025.x Cloud 五个官方文档版本，按官方集合严格标注可用版本避免死链（10.5 库不全，仅给文档库入口）；按包分片 JSON 增至 23 个
- 考证补全 9 个新包元数据，FM 包名修正为 Freight Management（原误标 Food）
- 两篇待发公众号文章（LN Session 介绍、站点介绍）数据口径同步至 12,125 条 / 23 包 / 208 模块组 / 多版本，二维码卡片重渲
- 新增「站点介绍」公众号文章全套物料（完整版 + 纯净版 HTML、封面、首页二维码、言序 payload）

## 2026-11-04
- **新增 `resources/ln-sessions.md`（LN Session 速查）**：基于 docs.infor.com LN 10.7 官方中文文档 BFS 采集 1,299 条 Session（14 包 / 86 模块组，含 tt 工具包 48 条常用功能），中文/英文描述双语，支持模糊搜索与包/模块筛选，按包分片 JSON 懒加载 + 官方文档直达链接，紧凑表格样式
- **长尾关键词工程**：Bing 种子矩阵扩采（4,039 词），新增 `resources/long-tail-keywords.md`（1,739 条长尾词，可搜索/筛选，附站内承接页直达）
- 新增 5 个针对性页面：`infor-faq.md`、`infor-pricing-tco.md`、`infor-login-guide.md`、`infor-consultant-career.md`、`ln-planning-guide.md`
- mkdocs.yml 新增「选型与实用指南」导航组
- 行业动态页（`resources/news.md`）大扩充：Gartner CPQ / 劳动力管理技术双领导者认可、Infor + Kinaxis 供应链计划合作、Enterprise AI Adoption Impact Index 第 2 版、Velocity Week 2026 充实、新客户落地与成效表、IBM i（XA/LX/System21）现代化路径、Agentic Enterprise 网络研讨
- Velocity Suite 架构增补（`by-product/infor-os.md`）：Industry AI Agents 扩为 LN 12+ 角色矩阵，Agentic Orchestrator 补 AWS Bedrock 运行时与护栏
- 版本动态（`resources/release-notes.md`）：2026.10 Industry AI Agents 矩阵扩至完整清单
- 产品页完善：`cpq.md` 新增 Gartner CPQ 2026 领导者认可；`wms.md` / `csi.md` 补充客户案例
- 仓库文档同步：README 结构树与里程碑更新至 v6.0、TODO 头部日期更新

## 2026-10-10
- 新增 `by-product/mes.md`（Infor MES 制造运营管理平台），并补全与 Factory Track / QMS 的交叉引用网络

## 2026-10-08
- 新增 `resources/hot-keywords.md`（基于 Bing 数据的 757 条 Infor 热门搜索关键词索引）
- 行业动态与版本动态同步：Velocity Suite / Industry AI、Gartner 多项领导者认可、分析师视窗
- 新增 6 个产品专题页（Velocity Suite 相关）与 Accure 工具收录
- 收录 .NET Baan 库、`ln-product-ids.md`（SLM 授权码）、`ln-package-codes.md`（包代码）

## 2026-05-09
- 新建 4 个薄弱产品页面：`fsm.md`、`nexus.md`、`sunsystems.md`、`cpq.md`
- 重写 `resources/consultants.md`，新增 9 家顾问公司
- 新建 `resources/case-studies.md`（客户案例聚合）
- 新建 `resources/ion-integration.md`（ION BOD 开发指南）
- 新建 `resources/release-notes.md`（版本动态追踪）
- 新建 `resources/certification-guide.md`（认证考试指南）
- 新建 `resources/jobs.md`（招聘求职资源）

## 2026-05-08
- 项目初始化
- 搭建 MkDocs + Material for MkDocs 框架
- 完成 `resources/` 下各分类文件基础结构
