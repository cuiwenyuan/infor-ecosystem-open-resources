# 🔎 外链可达性逐页复核报告

- 复核时间：2026-12-31 22:41:39
- 复核范围：docs/ 全量
- 文件数：196；外链引用：1412 处；去重 URL：730 条
- 检测方式：GET + 浏览器 UA + 重定向跟随 + 10s 超时 + 2 次重试（不跳过任何域名）

## ✅ 人工复核结论（全站基线）

- **27 条 404 分解**：8 条为文档模板/占位 URL（`ln-sessions.md` 中 6 条 `{pkg}/{mod}/{code}` 模板，`blogs.md`/`forums.md` 中 2 条 `yourusername` 占位），19 条为真实失效链接。
- **本轮已修复 2 条与本轮内容相关的真实 404**：
  1. `https://www.infor.com/en-au/blog/claude-in-manufacturing-operations` → 官方博客真实地址为 `https://www.infor.com/en-gb/blog/infor-anthropic-for-manufacturing-operations`（`ln-ai-agents-mcp.md`、`news.md`、`release-notes.md` 三处同步替换）。
  2. `https://www.seedops.co/activities/infor/velocity-suite-is-used-by-gl-nd-...` → SeedOps 已下线该活动页（返回「This page drifted out of orbit」）；`news.md` 已标注链接失效、不计为可核实依据。
- **剩余 17 条真实 404 全在历史页**（竞品页、顾问/论坛目录、旧版 Infor 培训与招聘页等），保留为下一轮治理清单；本轮不擅自改动历史内容。
- 110 条 403 与 23 条超时 / 23 条网络失败多为站点反爬或本地代理波动（GitHub、Wikipedia、SEC、Hexagon、社区站点等），与 `link_audit_2026-12-31.md` 结论一致，不计为真死链。

## 汇总（按去重 URL，修复前快照）

| 分类 | 数量 | 含义 |
|------|------|------|
| OK | 519 | 可达（2xx/3xx） |
| DEAD | 27 | 确认失效（404/410） |
| BLOCKED | 110 | 403/429 反爬或访问限制，需人工核实 |
| ERROR | 22 | 其他 4xx/5xx 或异常 |
| SSL | 6 | 证书/SSL 异常 |
| TIMEOUT | 23 | 超时（可能为站点慢/阻断） |
| NETWORK | 23 | 网络/代理连接失败 |

## ⚠️ DEAD（27 条）

| URL | 详情 | 重定向终址 |
|-----|------|-----------|
| https://careers.infor.com/zh_CN/ | HTTP 404 | https://careers.infor.com/zh_CN/ |
| https://docs.infor.com/ln/10.6/zh-cn/lnolh/help/{pkg}/{mod}/{code}.html | HTTP 404 | https://docs.infor.com/ln/10.6/en-us/lnolh/help/%7Bpkg%7D/%7Bmod%7D/%7Bcode%7D.html |
| https://docs.infor.com/ln/10.7/zh-cn/lnolh/help/{pkg}/{mod}/{code}.html | HTTP 404 | https://docs.infor.com/ln/10.7/en-us/lnolh/help/%7Bpkg%7D/%7Bmod%7D/%7Bcode%7D.html |
| https://docs.infor.com/ln/10.8/zh-cn/lnolh/{pkg}olh/help/{pkg}/{mod}/{code}.html | HTTP 404 | https://docs.infor.com/ln/10.8/en-us/lnolh/%7Bpkg%7Dolh/help/%7Bpkg%7D/%7Bmod%7D/%7Bcode%7D.html |
| https://docs.infor.com/ln/2024.x/zh-cn/lnolh/{pkg}olh/help/{pkg}/{mod}/{code}.html | HTTP 404 | https://docs.infor.com/ln/2024.x/en-us/lnolh/%7Bpkg%7Dolh/help/%7Bpkg%7D/%7Bmod%7D/%7Bcode%7D.html |
| https://docs.infor.com/ln/2025.x/en-us/lnolh/{pkg}olh/help/{pkg}/{mod}/{code}.html | HTTP 404 | https://docs.infor.com/ln/2025.x/en-us/lnolh/%7Bpkg%7Dolh/help/%7Bpkg%7D/%7Bmod%7D/%7Bcode%7D.html |
| https://docs.infor.com/wms/latest/en-us/ | HTTP 404 | https://docs.infor.com/wms/latest/en-us/ |
| https://docs.oracle.com/en/cloud/saas/erp/ | HTTP 404 | https://docs.oracle.com/en/cloud/saas/erp/ |
| https://github.com/cuiwenyuan/infor-ecosystem-open-resources/discussions | HTTP 404 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/discussions |
| https://github.com/yourusername/infor-ecosystem-nav/issues | HTTP 404 | https://github.com/yourusername/infor-ecosystem-nav/issues |
| https://github.com/yourusername/infor-ecosystem-nav/issues/new?template=feature-request.md | HTTP 404 | https://github.com/yourusername/infor-ecosystem-nav/issues/new?template=feature-request.md |
| https://infor-cloud.github.io/xtendm3/docs/ | HTTP 404 | https://infor-cloud.github.io/xtendm3/docs/ |
| https://samaconsultinginc.com/blogs/ | HTTP 404 | https://samaconsultinginc.com/blogs/ |
| https://www.ifs.com/products/ifs-applications/ | HTTP 404 | https://www.ifs.com/en/products/ifs-applications |
| https://www.infor.com/company/education | HTTP 404 | https://www.infor.com/company/education |
| https://www.infor.com/company/education/certifications | HTTP 404 | https://www.infor.com/company/education/certifications |
| https://www.infor.com/en-au/blog/claude-in-manufacturing-operations | HTTP 404 | https://www.infor.com/en-au/blog/claude-in-manufacturing-operations |
| https://www.qad.com/community | HTTP 404 | https://www.qad.com/community |
| https://www.qad.com/products/cloud-erp | HTTP 404 | https://www.qad.com/products/cloud-erp |
| https://www.runsyschina.com | HTTP 404 | https://www.runsyschina.com/ |
| https://www.runsyschina.com/case-item-82.html | HTTP 404 | https://www.runsyschina.com/case-item-82.html |
| https://www.sap.com/products/extended-warehouse-management.html | HTTP 404 | https://www.sap.com/products/extended-warehouse-management.html |
| https://www.sap.com/products/human-experience-management.html | HTTP 404 | https://www.sap.com/products/human-experience-management.html |
| https://www.seedops.co/activities/infor/velocity-suite-is-used-by-gl-nd-system-group-to-bring-together-process-mining-automation-and-ai-agents-to-create-a-more-standardized-way-of-working-across-its-operations-8779352 | HTTP 404 | https://www.seedops.co/activities/infor/velocity-suite-is-used-by-gl-nd-system-group-to-bring-together-process-mining-automation-and-ai-agents-to-create-a-more-standardized-way-of-working-across-its-operations-8779352 |
| https://www.theusergroup.org/membership-plans | HTTP 404 | https://www.theusergroup.org/membership-plans |
| https://www.workday.com/products/human-capital-management | HTTP 404 | https://www.workday.com/products/human-capital-management |
| https://xibis.nl/wp-content/uploads/2025/07/1262_Xibis_Infor-PLM-for-Discrete_ENG.pdf | HTTP 404 | https://xibis.nl/wp-content/uploads/2025/07/1262_Xibis_Infor-PLM-for-Discrete_ENG.pdf |

## ⚠️ BLOCKED（110 条）

| URL | 详情 | 重定向终址 |
|-----|------|-----------|
| http://job.jdzj.com/job3967073.shtml | HTTP 403（反爬/权限，需人工确认） | http://job.jdzj.com/job3967073.shtml |
| http://mp.weixin.qq.com/s?__biz=MzA4NTg5NDYxOA==&mid=2247484660&idx=1&sn=ed28c99197b1c57e890db3860dfcd8a7&chksm=9e3bdffaab193d8b5e345bc05d5ba8ac2e0acc5ffafe93a65f0c9a1994347b93b8393a13be9b#rd | HTTP 403（反爬/权限，需人工确认） | http://mp.weixin.qq.com/s?__biz=MzA4NTg5NDYxOA==&mid=2247484660&idx=1&sn=ed28c99197b1c57e890db3860dfcd8a7&chksm=9e3bdffaab193d8b5e345bc05d5ba8ac2e0acc5ffafe93a65f0c9a1994347b93b8393a13be9b#rd |
| http://mp.weixin.qq.com/s?__biz=MzIzMTc2MDQyOQ==&mid=2247492789&idx=1&sn=5405fd2c4d1aecf12ce6205a8a19beb5&chksm=e9e46f58fb8a07dc6383f21569131e3e5c9853a5a40776012af421eabdadf99aae97042e2e0a#rd | HTTP 403（反爬/权限，需人工确认） | http://mp.weixin.qq.com/s?__biz=MzIzMTc2MDQyOQ==&mid=2247492789&idx=1&sn=5405fd2c4d1aecf12ce6205a8a19beb5&chksm=e9e46f58fb8a07dc6383f21569131e3e5c9853a5a40776012af421eabdadf99aae97042e2e0a#rd |
| http://tsnt.com.cn | HTTP 403（反爬/权限，需人工确认） | http://tsnt.com.cn/ |
| http://www.eiconsulting.cn | HTTP 403（反爬/权限，需人工确认） | http://www.eiconsulting.cn/ |
| http://www.gree-wire.com/zh-cn/about | HTTP 403（反爬/权限，需人工确认） | http://www.gree-wire.com/zh-cn/about |
| http://www.itpub.net/ | HTTP 403（反爬/权限，需人工确认） | http://www.itpub.net/ |
| http://www.lawsonguru.com/ | HTTP 403（反爬/权限，需人工确认） | http://www.lawsonguru.com/ |
| http://www.leadsam.com | HTTP 403（反爬/权限，需人工确认） | http://www.leadsam.com/ |
| http://www.shcompass.com | HTTP 403（反爬/权限，需人工确认） | http://www.shcompass.com/ |
| http://www.xiaoshanjob.com/job3179139001.shtml | HTTP 403（反爬/权限，需人工确认） | http://www.xiaoshanjob.com/job3179139001.shtml |
| http://www.zhaoshangsoft.cn | HTTP 403（反爬/权限，需人工确认） | http://www.zhaoshangsoft.cn/ |
| http://yongyou.net.cn/products/nccloud.html | HTTP 403（反爬/权限，需人工确认） | http://yongyou.net.cn/products/nccloud.html |
| http://yongyou.net.cn/products/u9cloud.html | HTTP 403（反爬/权限，需人工确认） | http://yongyou.net.cn/products/u9cloud.html |
| https://alion.io/company/infor/news | HTTP 403（反爬/权限，需人工确认） | https://alion.io/company/infor/news |
| https://baike.baidu.com/view/589782.html?wtp=tt | HTTP 403（反爬/权限，需人工确认） | https://baike.baidu.com/item/Fourth%20Shift?wtp=tt |
| https://bebee.com/br/jobs/especialista-em-erp-gree-electric-appliances-do-brasil-manaus-amazonas--theirstack-724757899 | HTTP 403（反爬/权限，需人工确认） | https://bebee.com/br/jobs/especialista-em-erp-gree-electric-appliances-do-brasil-manaus-amazonas--theirstack-724757899 |
| https://bebee.com/br/jobs/especialista-em-erp-infor-ln-gree-electric-appliances-do-brasil-manaus-amazonas--theirstack-731519690 | HTTP 403（反爬/权限，需人工确认） | https://bebee.com/br/jobs/especialista-em-erp-infor-ln-gree-electric-appliances-do-brasil-manaus-amazonas--theirstack-731519690 |
| https://clutch.co/it-services/erp/infor | HTTP 403（反爬/权限，需人工确认） | https://clutch.co/it-services/erp/infor |
| https://community.oracle.com/ | HTTP 403（反爬/权限，需人工确认） | https://community.oracle.com/ |
| https://community.powerbi.com/ | HTTP 403（反爬/权限，需人工确认） | https://community.powerbi.com/ |
| https://community.sap.com/topics/ewm | HTTP 403（反爬/权限，需人工确认） | https://community.sap.com/topics/ewm |
| https://community.sap.com/topics/successfactors | HTTP 403（反爬/权限，需人工确认） | https://community.sap.com/topics/successfactors |
| https://community.theusergroup.org/api/1/auth/tug | HTTP 403（反爬/权限，需人工确认） | https://theusergroup.site-ym.com/lock.aspx?app_id=9fcee176-c50c-402e-821e-1544c65c3ef8&redirect_uri=https%3A%2F%2Fcommunity.theusergroup.org%2Fapi%2F1%2Fauth%2Ftug&scope=basic_profile |
| https://docbits.com/en/infor-rpa/ | HTTP 403（反爬/权限，需人工确认） | https://docbits.com/en/infor-rpa/ |
| https://finance.yahoo.com/technology/ai/articles/suppli-brings-autonomous-ar-execution-130900627.html | HTTP 403（反爬/权限，需人工确认） | https://finance.yahoo.com/technology/ai/articles/suppli-brings-autonomous-ar-execution-130900627.html |
| https://hexagon.com/about/news-media/press-releases/1931040/hexagon-to-acquire-infors-eam-business-and-form-a-broader-strategic-relationship-with-infor-and-koch | HTTP 403（反爬/权限，需人工确认） | https://hexagon.com/about/news-media/press-releases/1931040/hexagon-to-acquire-infors-eam-business-and-form-a-broader-strategic-relationship-with-infor-and-koch |
| https://hexagon.com/about/news-media/press-releases/1951921/hexagon-completes-the-acquisition-of-infors-eam-business-and-has-resolved-on-an-issue-in-kind | HTTP 403（反爬/权限，需人工确认） | https://hexagon.com/about/news-media/press-releases/1951921/hexagon-completes-the-acquisition-of-infors-eam-business-and-has-resolved-on-an-issue-in-kind |
| https://hexagon.com/solutions/enterprise-asset-management | HTTP 403（反爬/权限，需人工确认） | https://hexagon.com/solutions/enterprise-asset-management |
| https://lawsontalk.com/ | HTTP 403（反爬/权限，需人工确认） | https://lawsontalk.com/ |
| https://login.theusergroup.org/general/register_member_type.asp | HTTP 403（反爬/权限，需人工确认） | https://login.theusergroup.org/general/register_member_type.asp |
| https://m3ua.org.uk/ | HTTP 403（反爬/权限，需人工确认） | https://m3ua.org.uk/ |
| https://originalsoftware.com/applications/infor/community/ | HTTP 403（反爬/权限，需人工确认） | https://originalsoftware.com/applications/infor/community/ |
| https://partner.oracle.com/ | HTTP 403（反爬/权限，需人工确认） | https://www.oracle.com/opn/index.html |
| https://powerbi.microsoft.com/pricing/ | HTTP 403（反爬/权限，需人工确认） | https://powerbi.microsoft.com/pricing/ |
| https://samaintegrations.com/a-beginners-guide-to-infor-ion-integrations/ | HTTP 403（反爬/权限，需人工确认） | https://samaintegrations.com/a-beginners-guide-to-infor-ion-integrations/ |
| https://samaintegrations.com/what-are-infor-bods-and-how-do-they-power-integration-in-ion/ | HTTP 403（反爬/权限，需人工确认） | https://samaintegrations.com/what-are-infor-bods-and-how-do-they-power-integration-in-ion/ |
| https://stackoverflow.com/ | HTTP 403（反爬/权限，需人工确认） | https://stackoverflow.com/ |
| https://stackoverflow.com/questions/tagged/baan | HTTP 403（反爬/权限，需人工确认） | https://stackoverflow.com/questions/tagged/baan |
| https://stackoverflow.com/questions/tagged/baan+migration | HTTP 403（反爬/权限，需人工确认） | https://stackoverflow.com/questions/tagged/baan+migration |
| https://stackoverflow.com/questions/tagged/baan+or+infor-ln | HTTP 403（反爬/权限，需人工确认） | https://stackoverflow.com/questions/tagged/baan+or+infor-ln |
| https://stackoverflow.com/questions/tagged/infor-ion | HTTP 403（反爬/权限，需人工确认） | https://stackoverflow.com/questions/tagged/infor-ion |
| https://stackoverflow.com/questions/tagged/infor-ion+bod | HTTP 403（反爬/权限，需人工确认） | https://stackoverflow.com/questions/tagged/infor-ion+bod |
| https://stackoverflow.com/questions/tagged/infor-ion+oauth2 | HTTP 403（反爬/权限，需人工确认） | https://stackoverflow.com/questions/tagged/infor-ion+oauth2 |
| https://stackoverflow.com/questions/tagged/infor-ion+workflow | HTTP 403（反爬/权限，需人工确认） | https://stackoverflow.com/questions/tagged/infor-ion+workflow |
| https://stackoverflow.com/questions/tagged/infor-ln | HTTP 403（反爬/权限，需人工确认） | https://stackoverflow.com/questions/tagged/infor-ln |
| https://stackoverflow.com/questions/tagged/infor-ln+dal | HTTP 403（反爬/权限，需人工确认） | https://stackoverflow.com/questions/tagged/infor-ln+dal |
| https://stackoverflow.com/questions/tagged/infor-ln+extension | HTTP 403（反爬/权限，需人工确认） | https://stackoverflow.com/questions/tagged/infor-ln+extension |
| https://stackoverflow.com/questions/tagged/infor-ln+web-service | HTTP 403（反爬/权限，需人工确认） | https://stackoverflow.com/questions/tagged/infor-ln+web-service |
| https://stackoverflow.com/questions/tagged/infor-m3 | HTTP 403（反爬/权限，需人工确认） | https://stackoverflow.com/questions/tagged/infor-m3 |
| https://stackoverflow.com/questions/tagged/infor-m3+api | HTTP 403（反爬/权限，需人工确认） | https://stackoverflow.com/questions/tagged/infor-m3+api |
| https://stackoverflow.com/questions/tagged/infor-m3+h5 | HTTP 403（反爬/权限，需人工确认） | https://stackoverflow.com/questions/tagged/infor-m3+h5 |
| https://stackoverflow.com/questions/tagged/infor-m3+xtendm3 | HTTP 403（反爬/权限，需人工确认） | https://stackoverflow.com/questions/tagged/infor-m3+xtendm3 |
| https://stackoverflow.com/questions/tagged/infor-wms | HTTP 403（反爬/权限，需人工确认） | https://stackoverflow.com/questions/tagged/infor-wms |
| https://stackoverflow.com/questions/tagged/infor-wms+rest | HTTP 403（反爬/权限，需人工确认） | https://stackoverflow.com/questions/tagged/infor-wms+rest |
| https://stackoverflow.com/questions/tagged/infor-wms+wave | HTTP 403（反爬/权限，需人工确认） | https://stackoverflow.com/questions/tagged/infor-wms+wave |
| https://synergyresources.net | HTTP 403（反爬/权限，需人工确认） | https://synergyresources.net/ |
| https://technologyevaluation.com/ | HTTP 403（反爬/权限，需人工确认） | https://technologyevaluation.com/ |
| https://thecfoclub.com/tools/infor-review/ | HTTP 403（反爬/权限，需人工确认） | https://thecfoclub.com/tools/infor-review/ |
| https://wm-synergy.com/infor-cloudsuite-industrial-syteline-on-demand-demo-gallery/ | HTTP 403（反爬/权限，需人工确认） | https://wm-synergy.com/infor-cloudsuite-industrial-syteline-on-demand-demo-gallery/ |
| https://www.appsruntheworld.com/customers-database/vendors/view/Infor | HTTP 403（反爬/权限，需人工确认） | https://www.appsruntheworld.com/customers-database/vendors/view/Infor |
| https://www.businessinsider.tw/article/10818 | HTTP 403（反爬/权限，需人工确认） | https://www.businessinsider.tw/article/10818 |
| https://www.businesswire.com/news/home/20261117571599/en/Infor-and-Wholesail-Bring-Real-Time-Credit-Intelligence-to-HVAC-Electrical-and-Building-Materials-Distributors | HTTP 403（反爬/权限，需人工确认） | https://www.businesswire.com/news/home/20261117571599/en/Infor-and-Wholesail-Bring-Real-Time-Credit-Intelligence-to-HVAC-Electrical-and-Building-Materials-Distributors |
| https://www.capterra.com/p/181933/Infor-Distribution-SX-e/ | HTTP 403（反爬/权限，需人工确认） | https://www.capterra.com/p/181933/Infor-Distribution-SX-e/ |
| https://www.casestudies.com/company/infor | HTTP 429（限流，需人工确认） | https://www.casestudies.com/company/infor |
| https://www.crossroadsrmc.com/ | HTTP 403（反爬/权限，需人工确认） | https://www.crossroadsrmc.com/ |
| https://www.crossroadsrmc.com/Resources/Infor-ERP-Tips-News/ | HTTP 403（反爬/权限，需人工确认） | https://www.crossroadsrmc.com/Resources/Infor-ERP-Tips-News/ |
| https://www.crossroadsrmc.com/Software/Infor-LN-Baan/Customization-Without-Source-Code | HTTP 403（反爬/权限，需人工确认） | https://www.crossroadsrmc.com/Software/Infor-LN-Baan/Customization-Without-Source-Code |
| https://www.dckap.com/ | HTTP 403（反爬/权限，需人工确认） | https://www.dckap.com/ |
| https://www.dckap.com/blog/infor-integration/ | HTTP 403（反爬/权限，需人工确认） | https://www.dckap.com/blog/infor-integration/ |
| https://www.ewweb.com/business-management/e-biz/article/20919634/software-shake-up | HTTP 403（反爬/权限，需人工确认） | https://www.ewweb.com/business-management/e-biz/article/20919634/software-shake-up |
| https://www.featuredcustomers.com/ | HTTP 429（限流，需人工确认） | https://www.featuredcustomers.com/ |
| https://www.featuredcustomers.com/vendor/infor/case-studies | HTTP 429（限流，需人工确认） | https://www.featuredcustomers.com/vendor/infor/case-studies |
| https://www.g2.com/categories/infor-channel-partners | HTTP 403（反爬/权限，需人工确认） | https://www.g2.com/categories/infor-channel-partners |
| https://www.g2.com/products/infor-cloudsuite-industrial/reviews | HTTP 403（反爬/权限，需人工确认） | https://www.g2.com/products/infor-cloudsuite-industrial/reviews |
| https://www.g2.com/products/infor-customer-relationship-management-crm/features | HTTP 403（反爬/权限，需人工确认） | https://www.g2.com/products/infor-customer-relationship-management-crm/features |
| https://www.g2.com/products/sage-x3/reviews | HTTP 403（反爬/权限，需人工确认） | https://www.g2.com/products/sage-x3/reviews |
| https://www.gartner.com/en/insights/erp/magic-quadrant | HTTP 403（反爬/权限，需人工确认） | https://www.gartner.com/en/insights/erp/magic-quadrant |
| https://www.gartner.com/reviews/market/cloud-erp-for-product-centric-enterprises/vendor/infor | HTTP 403（反爬/权限，需人工确认） | https://www.gartner.com/reviews/market/cloud-erp-for-product-centric-enterprises/vendor/infor |
| https://www.hexagon.com/asset-management-industries | HTTP 403（反爬/权限，需人工确认） | https://www.hexagon.com/asset-management-industries |
| https://www.hexagon.com/solutions/asset-lifecycle-intelligence | HTTP 403（反爬/权限，需人工确认） | https://www.hexagon.com/solutions/asset-lifecycle-intelligence |
| https://www.itqlick.com/infor-erp | HTTP 403（反爬/权限，需人工确认） | https://www.itqlick.com/infor-erp |
| https://www.itqlick.com/infor-m3/demo | HTTP 403（反爬/权限，需人工确认） | https://www.itqlick.com/infor-m3/demo |
| https://www.itworksrec.de/ | HTTP 403（反爬/权限，需人工确认） | https://www.itworksrec.de/ |
| https://www.mynewsdesk.com/accure/news/accure-adds-ai-powered-automation-and-conversion-factory-2-dot-0-to-accure-cloudsuite-for-infor-m3-cutting-legacy-migration-time-from-months-to-days-507573 | HTTP 403（反爬/权限，需人工确认） | https://www.mynewsdesk.com/accure/news/accure-adds-ai-powered-automation-and-conversion-factory-2-dot-0-to-accure-cloudsuite-for-infor-m3-cutting-legacy-migration-time-from-months-to-days-507573 |
| https://www.nogalis.com/ | HTTP 403（反爬/权限，需人工确认） | https://www.nogalis.com/ |
| https://www.oracle.com/erp/ | HTTP 403（反爬/权限，需人工确认） | https://www.oracle.com/erp/ |
| https://www.pcmag.com/encyclopedia/term/mapics | HTTP 403（反爬/权限，需人工确认） | https://www.pcmag.com/encyclopedia/term/mapics |
| https://www.rpic.com/ | HTTP 403（反爬/权限，需人工确认） | https://www.rpic.com/ |
| https://www.rpic.com/downloads/2026-infor-community-survey-results-takeaways/ | HTTP 403（反爬/权限，需人工确认） | https://www.rpic.com/downloads/2026-infor-community-survey-results-takeaways/ |
| https://www.rpic.com/podcasts/ | HTTP 403（反爬/权限，需人工确认） | https://www.rpic.com/podcasts/ |
| https://www.rpic.com/wp-content/uploads/2026/02/RPI-Infor-Community-Insights-Infographic-2026.pdf | HTTP 403（反爬/权限，需人工确认） | https://www.rpic.com/wp-content/uploads/2026/02/RPI-Infor-Community-Insights-Infographic-2026.pdf |
| https://www.sage.com/en-us/products/sage-x3/ | HTTP 403（反爬/权限，需人工确认） | https://www.sage.com/en-us/products/sage-x3/ |
| https://www.sec.gov/Archives/edgar/data/1344632/000115752310000080/a6135274ex99_1.htm | HTTP 403（反爬/权限，需人工确认） | https://www.sec.gov/Archives/edgar/data/1344632/000115752310000080/a6135274ex99_1.htm |
| https://www.sec.gov/Archives/edgar/data/1556148/000119312512423442/d423454d10q.htm | HTTP 403（反爬/权限，需人工确认） | https://www.sec.gov/Archives/edgar/data/1556148/000119312512423442/d423454d10q.htm |
| https://www.sec.gov/Archives/edgar/data/1556148/000119312520099046/d904977dex991.htm | HTTP 403（反爬/权限，需人工确认） | https://www.sec.gov/Archives/edgar/data/1556148/000119312520099046/d904977dex991.htm |
| https://www.sec.gov/Archives/edgar/data/938481/000119312506001715/dex994.htm | HTTP 403（反爬/权限，需人工确认） | https://www.sec.gov/Archives/edgar/data/938481/000119312506001715/dex994.htm |
| https://www.solutionsx.com/ | HTTP 403（反爬/权限，需人工确认） | https://www.solutionsx.com/ |
| https://www.tableau.com/pricing | HTTP 403（反爬/权限，需人工确认） | https://www.tableau.com/pricing |
| https://www.tcs.com/ | HTTP 403（反爬/权限，需人工确认） | https://www.tcs.com/ |
| https://www.technologyevaluation.com/publications/v/infor-12888/c/erp | HTTP 403（反爬/权限，需人工确认） | https://www.technologyevaluation.com/publications/v/infor-12888/c/erp |
| https://www.udemy.com/courses/search/?q=erp | HTTP 403（反爬/权限，需人工确认） | https://www.udemy.com/courses/search/?q=erp |
| https://www.zhihu.com/search?type=content&q=ERP+选型 | HTTP 403（反爬/权限，需人工确认） | https://www.zhihu.com/search?type=content&q=ERP+%E9%80%89%E5%9E%8B |
| https://www.zhihu.com/search?type=content&q=Infor+ERP | HTTP 403（反爬/权限，需人工确认） | https://www.zhihu.com/search?type=content&q=Infor+ERP |
| https://www.zhihu.com/search?type=content&q=infor | HTTP 403（反爬/权限，需人工确认） | https://www.zhihu.com/search?type=content&q=infor |
| https://www.zhihu.com/search?type=content&q=制造业数字化 | HTTP 403（反爬/权限，需人工确认） | https://www.zhihu.com/search?type=content&q=%E5%88%B6%E9%80%A0%E4%B8%9A%E6%95%B0%E5%AD%97%E5%8C%96 |
| https://zhuanlan.zhihu.com/p/104421828 | HTTP 403（反爬/权限，需人工确认） | https://zhuanlan.zhihu.com/p/104421828 |
| https://zhuanlan.zhihu.com/p/1978771197283043103 | HTTP 403（反爬/权限，需人工确认） | https://zhuanlan.zhihu.com/p/1978771197283043103 |
| https://zhuanlan.zhihu.com/p/357605915 | HTTP 403（反爬/权限，需人工确认） | https://zhuanlan.zhihu.com/p/357605915 |
| https://zhuanlan.zhihu.com/p/503636078 | HTTP 403（反爬/权限，需人工确认） | https://zhuanlan.zhihu.com/p/503636078 |

## ⚠️ ERROR（22 条）

| URL | 详情 | 重定向终址 |
|-----|------|-----------|
| https://... | InvalidURL: URL has an invalid label. | - |
| https://blog.csdn.net/2401_85211680/article/details/139267958 | HTTP 521 | https://blog.csdn.net/2401_85211680/article/details/139267958 |
| https://blog.csdn.net/2401_85211680/article/details/139280173 | HTTP 521 | https://blog.csdn.net/2401_85211680/article/details/139280173 |
| https://blog.csdn.net/2401_85211680/article/details/139294011 | HTTP 521 | https://blog.csdn.net/2401_85211680/article/details/139294011 |
| https://blog.csdn.net/azdong/article/details/107005290 | HTTP 521 | https://blog.csdn.net/azdong/article/details/107005290 |
| https://blog.csdn.net/gitblog_06727/article/details/147608013 | HTTP 521 | https://blog.csdn.net/gitblog_06727/article/details/147608013 |
| https://download.csdn.net/blog/column/12787182/142907922 | HTTP 521 | https://download.csdn.net/blog/column/12787182/142907922 |
| https://guidetechnologies.com/ | HTTP 520 | https://guidetechnologies.com/ |
| https://liaoning.zhaobiao.cn/succeed_v_b7ae9905dac2ceef4a6b6be98a59987a.html | HTTP 521 | https://liaoning.zhaobiao.cn/succeed_v_b7ae9905dac2ceef4a6b6be98a59987a.html |
| https://linkedin.com/groups/3875862/?_l=fr | HTTP 451 | https://www.linkedin.cn/incareer/home |
| https://linkedin.com/in/yourprofile | HTTP 451 | https://www.linkedin.cn/incareer/in/yourprofile |
| https://www.fmtconsultants.com/ | HTTP 525 | https://www.fmtconsultants.com/ |
| https://www.infor.cn/ | TooManyRedirects: Exceeded 30 redirects. | - |
| https://www.infor.com | TooManyRedirects: Exceeded 30 redirects. | - |
| https://www.infor.com/ | TooManyRedirects: Exceeded 30 redirects. | - |
| https://www.linkedin.com/company/infor/jobs/ | HTTP 451 | https://www.linkedin.cn/incareer/company/infor/jobs/ |
| https://www.linkedin.com/company/ln-north-america-user-group/ | HTTP 451 | https://www.linkedin.cn/incareer/company/ln-north-america-user-group/ |
| https://www.linkedin.com/company/msc-consulting-group | HTTP 451 | https://www.linkedin.cn/incareer/company/msc-consulting-group |
| https://www.linkedin.com/groups/3774019 | HTTP 451 | https://www.linkedin.cn/incareer/home |
| https://www.linkedin.com/groups/3944848/ | HTTP 451 | https://www.linkedin.cn/incareer/home |
| https://www.linkedin.com/pulse/integration-infor-erp-coleman-ai-microsoft-copilot-50-ramasamy-phd--lg2vc | HTTP 451 | https://www.linkedin.cn/incareer/pulse/integration-infor-erp-coleman-ai-microsoft-copilot-50-ramasamy-phd--lg2vc |
| https://www.linkedin.com/showcase/infor-partner-network | HTTP 451 | https://www.linkedin.cn/incareer/home |

## ⚠️ SSL（6 条）

| URL | 详情 | 重定向终址 |
|-----|------|-----------|
| https://manhattanassociates.com/ | 证书/SSL 异常 | - |
| https://www.facebook.com/profile.php?id=100089594634852 | 证书/SSL 异常 | - |
| https://www.google.com/search?q= | 证书/SSL 异常 | - |
| https://www.google.com/search?q='+encodeURIComponent(r[0])+ | 证书/SSL 异常 | - |
| https://www.manhattanassociates.com/en-us/solutions/warehouse-management | 证书/SSL 异常 | - |
| https://www.reddit.com/r/ERP/ | 证书/SSL 异常 | - |

## ⚠️ TIMEOUT（23 条）

| URL | 详情 | 重定向终址 |
|-----|------|-----------|
| https://astral-consulting.com/ | 连接或读取超时 | - |
| https://baanrepo.vercel.app | 连接或读取超时 | - |
| https://en.wikipedia.org/wiki/Baan_Corporation | 连接或读取超时 | - |
| https://en.wikipedia.org/wiki/Infor | 连接或读取超时 | - |
| https://en.wikipedia.org/wiki/Infor_XA | 连接或读取超时 | - |
| https://inferenceloops.com/en/blog/a2a-and-the-agent-internet | 连接或读取超时 | - |
| https://instagram.com/clubum3france/ | 连接或读取超时 | - |
| https://jobradar.live/ilan/ac3c1b5a-6601-49d9-8473-70dc08784517 | 连接或读取超时 | - |
| https://pcgservices.com/wp-content/uploads/2023/03/Infor-Manufacturing-Execution-System.pdf | 连接或读取超时 | - |
| https://pexon.com/connectors/infor | 连接或读取超时 | - |
| https://sanyukta-888.medium.com/a-kick-start-guide-to-build-a-custom-api-with-infor-xtend-m3-in-a-multi-tenant-environment-55168ca55849 | 连接或读取超时 | - |
| https://twitter.com/cuiwenyuan | 连接或读取超时 | - |
| https://www.digiwin.com/ | 连接或读取超时 | - |
| https://www.erpimplementation.eu/en/erp-weekly-watch-17-21-november-2026-acquisition-sovereign-cloud-ai-agents | 连接或读取超时 | - |
| https://www.erpresearch.com/ | 连接或读取超时 | - |
| https://www.erpresearch.com/compare/oracle-vs-infor | 连接或读取超时 | - |
| https://www.erpresearch.com/en-gb/infor-partners-uk | 连接或读取超时 | - |
| https://www.erpresearch.com/en-us/infor-cloudsuite-for-healthcare | 连接或读取超时 | - |
| https://www.erpresearch.com/en-us/infor-cloudsuite-quality-management-qms | 连接或读取超时 | - |
| https://www.youtube.com/@CrossRoadsERP | 连接或读取超时 | - |
| https://www.youtube.com/@VisualSouth | 连接或读取超时 | - |
| https://www.youtube.com/c/Infor | 连接或读取超时 | - |
| https://www.youtube.com/channel/UCYT7snIHzheVwSx4M7DFuVA | 连接或读取超时 | - |

## ⚠️ NETWORK（23 条）

| URL | 详情 | 重定向终址 |
|-----|------|-----------|
| http://127.0.0.1:8000 | 网络/代理连接失败 | - |
| https://api.example.com/v1/data | 网络/代理连接失败 | - |
| https://community.blueyonder.com/ | 网络/代理连接失败 | - |
| https://customerfx.com/ | 网络/代理连接失败 | - |
| https://customerfx.com/articles/InforCRM/ | 网络/代理连接失败 | - |
| https://developers.infor.com/ | 网络/代理连接失败 | - |
| https://docs.xtendm3.com/ | 网络/代理连接失败 | - |
| https://godlan.com | 网络/代理连接失败 | - |
| https://godlan.com/ | 网络/代理连接失败 | - |
| https://infor.avature.net/zh_CN/consultingservicesjobs | 网络/代理连接失败 | - |
| https://www.reddit.com/r/manufacturing/ | 网络/代理连接失败 | - |
| https://your-tenant.infor.com | 网络/代理连接失败 | - |
| https://your-tenant.infor.com/InforIONAPI/bod | 网络/代理连接失败 | - |
| https://your-tenant.infor.com/InforIONAPI/bod/status/{bod-id} | 网络/代理连接失败 | - |
| https://your-tenant.infor.com/InforIONAPI/oauth2/token | 网络/代理连接失败 | - |
| https://your-tenant.infor.com/`） | 网络/代理连接失败 | - |
| https://your-tenant.infor.com/api/v1/health | 网络/代理连接失败 | - |
| https://your-tenant.infor.com/api/v1/items | 网络/代理连接失败 | - |
| https://your-tenant.infor.com/api/v1/userinfo | 网络/代理连接失败 | - |
| https://your-wms-tenant.infor.com/wms/api/v1/health | 网络/代理连接失败 | - |
| https://your-wms-tenant.infor.com/wms/api/v1/items/10001 | 网络/代理连接失败 | - |
| https://your-wms-tenant.infor.com/wms/api/v1/orders/outbound | 网络/代理连接失败 | - |
| https://zcwzc.com/bid-info/220607 | 网络/代理连接失败 | - |

## 逐页明细

### `docs/about.md`（13/14 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 42 | https://docs.infor.com | OK HTTP 200 |
| 43 | https://www.infor.com/customer-success/education | OK HTTP 200 |
| 54 | https://www.mkdocs.org/ | OK HTTP 200 |
| 55 | https://squidfunk.github.io/mkdocs-material/ | OK HTTP 200 |
| 97 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/issues/new | OK HTTP 200 |
| 98 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/pulls | OK HTTP 200 |
| 123 | https://creativecommons.org/licenses/by-sa/4.0/ | OK HTTP 200 |
| 133 | https://www.infor.com/company/ | OK HTTP 200 |
| 141 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/issues | OK HTTP 200 |
| 142 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/discussions | DEAD HTTP 404 |
| 154 | https://www.mkdocs.org/ | OK HTTP 200 |
| 155 | https://squidfunk.github.io/mkdocs-material/ | OK HTTP 200 |
| 156 | https://pages.github.com/ | OK HTTP 200 |
| 180 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources | OK HTTP 200 |

### `docs/by-product/birst.md`（1/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 91 | https://docs.infor.com/birst/ | OK HTTP 200 |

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

### `docs/by-product/cpq.md`（9/9 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 64 | https://community.infor.com/ | OK HTTP 200 |
| 65 | https://community.infor.com/ | OK HTTP 200 |
| 79 | https://samaconsultinginc.com/blogs/maximizing-sales-efficiency-with-infor-cpq-a-step-by-step-guide/ | OK HTTP 200 |
| 80 | https://inforlogic.com/blog/infor-cpq-for-manufacturers/ | OK HTTP 200 |
| 81 | https://renaissancetech.com/ | OK HTTP 200 |
| 82 | https://www.infor.cn/resources/cpq-reinvents-the-buying-experience | OK HTTP 200 |
| 83 | https://dam.infor.com/api/public/content/e56b26661dd54ae3bed647d34eb4861b?v=154e1780 | OK HTTP 200 |
| 88 | https://www.infor.com/products/ | OK HTTP 200 |
| 89 | https://marketplace.infor.com/ | OK HTTP 200 |

### `docs/by-product/crm.md`（3/9 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 64 | https://community.infor.com/ | OK HTTP 200 |
| 65 | https://customerfx.com/ | NETWORK 网络/代理连接失败 |
| 70 | https://customerfx.com/ | NETWORK 网络/代理连接失败 |
| 71 | https://www.fmtconsultants.com/ | ERROR HTTP 525 |
| 76 | https://customerfx.com/articles/InforCRM/ | NETWORK 网络/代理连接失败 |
| 77 | https://www.taloflow.ai/guides/products/inforcrm | OK HTTP 200 |
| 78 | https://www.g2.com/products/infor-customer-relationship-management-crm/features | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 83 | https://www.infor.com/products/ | OK HTTP 200 |
| 84 | https://customerfx.com/ | NETWORK 网络/代理连接失败 |

### `docs/by-product/d-epm.md`（1/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 84 | https://docs.infor.com/ | OK HTTP 200 |

### `docs/by-product/data-platform.md`（5/5 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 14 | https://www.infor.com/platform/data-insights/data-fabric | OK HTTP 200 |
| 22 | https://www.infor.com/resources/data-fabric-stream-pipelines | OK HTTP 200 |
| 28 | https://www.infor.com/platform/data-insights/process-intelligence | OK HTTP 200 |
| 42 | https://www.infor.com/platform/application-development/robotic-process-automation | OK HTTP 200 |
| 52 | https://www.infor.com/en/products | OK HTTP 200 |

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

### `docs/by-product/eam.md`（7/11 可达）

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
| 84 | https://hexagon.com/solutions/enterprise-asset-management | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 85 | https://docs.infor.com | OK HTTP 200 |
| 112 | https://progressive-tsl.com/press-release-sparrows-group-engages-progressive/ | OK HTTP 200 |

### `docs/by-product/factory-track.md`（3/4 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 92 | https://samaconsultinginc.com/blogs/getting-the-most-out-of-infor-factory-track-tips-and-tricks-for-optimizing-performance/ | OK HTTP 200 |
| 93 | https://samaconsultinginc.com/blogs/maximizing-factory-efficiency-with-infor-factory-track-a-comprehensive-technical-overview/ | OK HTTP 200 |
| 94 | https://manufacturingdigital.com/smart-manufacturing/a-deep-dive-into-mes-functionality-at-infor | OK HTTP 200 |
| 95 | https://pcgservices.com/wp-content/uploads/2023/03/Infor-Manufacturing-Execution-System.pdf | TIMEOUT 连接或读取超时 |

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

### `docs/by-product/fsm.md`（6/6 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 56 | https://community.infor.com/ | OK HTTP 200 |
| 57 | https://community.infor.com/ | OK HTTP 200 |
| 71 | https://cdn2.hubspot.net/hubfs/2623780/VisualSouth_Nov2016/pdf/Infor_Service_Management_for_Field_Service_brochure.pdf | OK HTTP 200 |
| 72 | https://www.infor.com/solutions/service-sales/field-service | OK HTTP 200 |
| 73 | https://docs.infor.com/ | OK HTTP 200 |
| 78 | https://www.infor.com/solutions/service-sales/field-service | OK HTTP 200 |

### `docs/by-product/hcm.md`（5/5 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 60 | https://community.infor.com/ | OK HTTP 200 |
| 61 | https://www.linkedin.com | OK HTTP 200 |
| 69 | https://www.suretysystems.com/insights/infor-hcm-your-complete-guide-to-streamlined-human-resources/ | OK HTTP 200 |
| 70 | https://samaconsultinginc.com/ | OK HTTP 200 |
| 75 | https://docs.infor.com | OK HTTP 200 |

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

### `docs/by-product/ion.md`（10/10 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 97 | https://schema.infor.com/ | OK HTTP 200 |
| 103 | https://schema.infor.com/9.0/ | OK HTTP 200 |
| 104 | https://schema.infor.com/2.15.x/ | OK HTTP 200 |
| 105 | https://schema.infor.com/2.14.x/ | OK HTTP 200 |
| 106 | https://schema.infor.com/2.13.x/ | OK HTTP 200 |
| 107 | https://schema.infor.com/2.12.x/ | OK HTTP 200 |
| 108 | https://schema.infor.com/ | OK HTTP 200 |
| 144 | https://schema.infor.com/9.0/BODs/Developer/ | OK HTTP 200 |
| 198 | https://docs.infor.com/ | OK HTTP 200 |
| 199 | https://schema.infor.com/ | OK HTTP 200 |

### `docs/by-product/ln-product-ids.md`（2/2 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 174 | https://docs.infor.com/ln/10.8/en-us/lnesolh/lnstudiodg/iex1504268054460.html | OK HTTP 200 |
| 175 | https://docs.infor.com/ln/10.8/en-us/lnesolh/refesag_op/ttomslm_license_management_and_validation.html | OK HTTP 200 |

### `docs/by-product/lx.md`（5/5 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 24 | https://www.infor.com/products/lx | OK HTTP 200 |
| 30 | https://www.infor.com/news/infor-celebrates-20-years-industry-first-industry-always | OK HTTP 200 |
| 30 | https://wiki.mbalib.com/wiki/Infor%E5%85%AC%E5%8F%B8 | OK HTTP 200 |
| 31 | https://www.infor.com/products/lx | OK HTTP 200 |
| 63 | https://www.itjungle.com/2022/05/25/why-infors-idf-is-important-for-customer-innovation/ | OK HTTP 200 |

### `docs/by-product/mes.md`（2/3 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 133 | https://manufacturingdigital.com/smart-manufacturing/a-deep-dive-into-mes-functionality-at-infor | OK HTTP 200 |
| 134 | https://pcgservices.com/wp-content/uploads/2023/03/Infor-Manufacturing-Execution-System.pdf | TIMEOUT 连接或读取超时 |
| 135 | https://samaconsultinginc.com/blogs/maximizing-factory-efficiency-with-infor-factory-track-a-comprehensive-technical-overview/ | OK HTTP 200 |

### `docs/by-product/mongoose.md`（2/2 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 19 | https://www.infor.com/platform/application-development/mongoose | OK HTTP 200 |
| 19 | https://www.infor.com/en/products | OK HTTP 200 |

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

### `docs/by-product/qms.md`（1/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 89 | https://docs.infor.com/ | OK HTTP 200 |

### `docs/by-product/rhythm-commerce.md`（4/4 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | https://www.infor.com/solutions/service-sales/ecommerce | OK HTTP 200 |
| 17 | https://www.infor.com/en/products | OK HTTP 200 |
| 18 | https://dam.infor.com/api/public/content/36f43fb271c1450496b9e301fefd242f?v=eaa3b9d2 | OK HTTP 200 |
| 40 | https://www.infor.com/resources/cycleurope | OK HTTP 200 |

### `docs/by-product/sunsystems.md`（8/8 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 63 | https://community.infor.com/ | OK HTTP 200 |
| 64 | https://community.infor.com/ | OK HTTP 200 |
| 78 | https://sunsystems.co.uk/blog/ | OK HTTP 200 |
| 79 | https://blog.trginternational.com/topic/infor-sunsystems | OK HTTP 200 |
| 80 | https://www.finansys.com/blog/ | OK HTTP 200 |
| 81 | https://www.eclgrp.com/blog/infor-sunsystems-cloud-october-2025-release-highlights | OK HTTP 200 |
| 82 | https://www.infor.com/en-sg/resources/infor-sunsystems-cloud-redefines-finance | OK HTTP 200 |
| 87 | https://www.infor.com/products/sunsystems | OK HTTP 200 |

### `docs/by-product/supply-planning.md`（1/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 87 | https://docs.infor.com/ | OK HTTP 200 |

### `docs/by-product/system21.md`（5/5 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 24 | https://www.infor.com/products/system21 | OK HTTP 200 |
| 30 | https://m.e-works.net.cn/interview/leader_173.htm | OK HTTP 200 |
| 30 | https://tech.sina.com.cn/it/2008-06-17/02372261929.shtml | OK HTTP 200 |
| 30 | https://wiki.mbalib.com/wiki/Infor%E5%85%AC%E5%8F%B8 | OK HTTP 200 |
| 53 | https://www.itjungle.com/2022/05/25/why-infors-idf-is-important-for-customer-innovation/ | OK HTTP 200 |

### `docs/by-product/velocity-suite.md`（2/2 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 23 | https://www.infor.com/platform/velocity-suite | OK HTTP 200 |
| 23 | https://www.infor.com/products/cloud-strategy | OK HTTP 200 |

### `docs/by-product/visual.md`（7/7 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | https://ised-isde.canada.ca/cipo/trademark-search/1055918?lang=eng&langUrl=%3Flang%3Dfre | OK HTTP 200 |
| 17 | https://www.lillyworks.com/blog/from-ibm-to-lillyworks-an-evolution | OK HTTP 200 |
| 19 | https://www.infor.com/en/products | OK HTTP 200 |
| 22 | https://www.infor.com/products/visual | OK HTTP 200 |
| 38 | https://www.infor.com/customer-stories/accurounds | OK HTTP 200 |
| 39 | https://www.infor.com/customer-stories/major-tool-and-machine | OK HTTP 200 |
| 40 | https://www.infor.com/resources/exhibit-concepts | OK HTTP 200 |

### `docs/by-product/wms.md`（1/2 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 125 | https://blog.csdn.net/gitblog_06727/article/details/147608013 | ERROR HTTP 521 |
| 131 | https://education.infor.com/ | OK HTTP 200 |

### `docs/by-product/xa.md`（8/10 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 24 | https://www.infor.com/products/xa | OK HTTP 200 |
| 30 | https://en.wikipedia.org/wiki/Infor_XA | TIMEOUT 连接或读取超时 |
| 30 | https://www.pcmag.com/encyclopedia/term/mapics | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 30 | https://wiki.mbalib.com/wiki/Infor%E5%85%AC%E5%8F%B8 | OK HTTP 200 |
| 33 | https://wiki.mbalib.com/wiki/Infor%E5%85%AC%E5%8F%B8 | OK HTTP 200 |
| 34 | https://www.infor.com/news/infor-celebrates-20-years-industry-first-industry-always | OK HTTP 200 |
| 40 | https://www.infor.com/products/xa | OK HTTP 200 |
| 50 | https://www.itjungle.com/2022/05/25/why-infors-idf-is-important-for-customer-innovation/ | OK HTTP 200 |
| 54 | https://www.itjungle.com/2022/05/25/why-infors-idf-is-important-for-customer-innovation/ | OK HTTP 200 |
| 65 | https://wiki.mbalib.com/wiki/Infor%E5%85%AC%E5%8F%B8 | OK HTTP 200 |

### `docs/by-product/yms.md`（1/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 88 | https://docs.infor.com/ | OK HTTP 200 |

### `docs/by-region/asia-pacific.md`（11/11 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 23 | https://www.tarento.com/infor/ | OK HTTP 200 |
| 31 | https://coservesolutions.com | OK HTTP 200 |
| 58 | https://genesissoftwares.co.in/ | OK HTTP 200 |
| 66 | https://globalbaan.com/ | OK HTTP 200 |
| 74 | https://m3uga.org/ | OK HTTP 200 |
| 75 | https://community.infor.com/ | OK HTTP 200 |
| 76 | https://www.tarento.com/infor/ | OK HTTP 200 |
| 82 | https://www.tarento.com/ | OK HTTP 200 |
| 83 | https://www.netray.co/resources/ | OK HTTP 200 |
| 84 | https://fortude.co/blog/ | OK HTTP 200 |
| 88 | https://partners.infor.com/?dv=true&apac=true | OK HTTP 200 |

### `docs/by-region/china.md`（7/14 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 46 | http://tsnt.com.cn | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 55 | http://www.leadsam.com | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 63 | https://www.banray.com.cn | OK HTTP 200 |
| 71 | http://www.zhaoshangsoft.cn | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 85 | https://www.runsyschina.com | DEAD HTTP 404 |
| 93 | http://www.eiconsulting.cn | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 100 | http://www.shcompass.com | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 108 | https://cloud.tencent.com/developer/article/1395725 | OK HTTP 200 |
| 109 | https://www.grapecity.com.cn/blogs/huozige-infor-erp | OK HTTP 200 |
| 110 | https://download.csdn.net/blog/column/12787182/ | OK HTTP 200 |
| 111 | https://blog.csdn.net/2401_85211680/article/details/139294011 | ERROR HTTP 521 |
| 112 | https://cloud.tencent.com/developer/article/1889346 | OK HTTP 200 |
| 118 | https://www.infor.cn/partners/find-a-partner | OK HTTP 200 |
| 119 | https://www.infor.cn/partners | OK HTTP 200 |

### `docs/by-region/europe.md`（8/12 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 23 | https://www.columbusglobal.com | OK HTTP 200 |
| 33 | https://www.lightning-erp.com | OK HTTP 200 |
| 42 | https://www.mashfrog.com | OK HTTP 200 |
| 51 | https://www.xencoreglobal.com | OK HTTP 200 |
| 58 | https://www.linkedin.com/company/msc-consulting-group | ERROR HTTP 451 |
| 66 | https://m3ua.org.uk/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 67 | https://community.infor.com/ | OK HTTP 200 |
| 68 | https://erpcommunity.com/groups/infor | OK HTTP 200 |
| 74 | https://www.columbusglobal.com/ | OK HTTP 200 |
| 75 | https://www.mashfrog.com | OK HTTP 200 |
| 76 | https://www.erpresearch.com/en-gb/infor-partners-uk | TIMEOUT 连接或读取超时 |
| 77 | https://www.itworksrec.de/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |

### `docs/by-region/north-america.md`（12/17 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 22 | https://godlan.com | NETWORK 网络/代理连接失败 |
| 30 | https://www.decision.com | OK HTTP 200 |
| 37 | https://www.visualsouth.com | OK HTTP 200 |
| 44 | https://samaconsultinginc.com | OK HTTP 200 |
| 51 | https://pcgservices.com | OK HTTP 200 |
| 58 | https://nexgentech.ai | OK HTTP 200 |
| 79 | https://www.cercatechnology.com | OK HTTP 200 |
| 84 | https://synergyresources.net | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 92 | https://www.rpic.com/podcasts/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 93 | https://www.visualsouth.com/blog/infor-erp-training | OK HTTP 200 |
| 94 | https://www.crossroadsrmc.com/Resources/Infor-ERP-Tips-News/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 95 | https://www.decision.com/ | OK HTTP 200 |
| 96 | https://godlan.com | NETWORK 网络/代理连接失败 |
| 102 | https://eduportal.infor.com/education/Tutorials | OK HTTP 200 |
| 103 | https://www.visualsouth.com/ | OK HTTP 200 |
| 109 | https://workik.com/infor-erp-code-generator | OK HTTP 200 |
| 110 | https://marketplace.infor.com/en-US/home | OK HTTP 200 |

### `docs/china/blogs.md`（10/16 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 18 | https://blog.csdn.net/2401_85211680/article/details/139294011 | ERROR HTTP 521 |
| 19 | https://blog.csdn.net/2401_85211680/article/details/139280173 | ERROR HTTP 521 |
| 20 | https://download.csdn.net/blog/column/12787182/ | OK HTTP 200 |
| 26 | https://so.csdn.net/so/search?q=Infor | OK HTTP 200 |
| 27 | https://so.csdn.net/so/search?q=Infor | OK HTTP 200 |
| 35 | https://www.zhihu.com/search?type=content&q=Infor+ERP | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 36 | https://www.zhihu.com/search?type=content&q=ERP+选型 | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 37 | https://www.zhihu.com/search?type=content&q=制造业数字化 | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 45 | https://cloud.tencent.com/developer/article/1395725 | OK HTTP 200 |
| 46 | https://cloud.tencent.com/developer/article/1889346 | OK HTTP 200 |
| 47 | https://cloud.tencent.com/developer/search/article?q=Infor | OK HTTP 200 |
| 56 | https://cloud.tencent.com/developer/user/1550982 | OK HTTP 200 |
| 68 | https://wenku.baidu.com/search?word=Infor+LN | OK HTTP 200 |
| 69 | https://zhidao.baidu.com/search?word=Infor+ERP | OK HTTP 200 |
| 78 | http://www.itpub.net/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 79 | https://www.zhihu.com/ | OK HTTP 200 |

### `docs/china/case-studies.md`（1/3 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 62 | https://www.infor.com/ | ERROR TooManyRedirects: Exceeded 30 redirects. |
| 63 | https://www.infor.cn/ | ERROR TooManyRedirects: Exceeded 30 redirects. |
| 64 | https://www.huaweicloud.com/cases.html | OK HTTP 200 |

### `docs/china/consultants.md`（0/3 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 23 | https://www.runsyschina.com | DEAD HTTP 404 |
| 33 | http://www.eiconsulting.cn | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 42 | http://www.shcompass.com | BLOCKED HTTP 403（反爬/权限，需人工确认） |

### `docs/china/contact.md`（5/8 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 110 | https://www.infor.cn/ | ERROR TooManyRedirects: Exceeded 30 redirects. |
| 113 | https://www.infor.com/support | OK HTTP 200 |
| 114 | https://community.infor.com/ | OK HTTP 200 |
| 117 | https://www.infor.cn/partners | OK HTTP 200 |
| 144 | https://www.infor.cn/ | ERROR TooManyRedirects: Exceeded 30 redirects. |
| 145 | https://www.infor.com/ | ERROR TooManyRedirects: Exceeded 30 redirects. |
| 146 | https://www.infor.cn/partners/find-a-partner | OK HTTP 200 |
| 151 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/issues | OK HTTP 200 |

### `docs/china/index.md`（8/13 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 50 | https://cloud.tencent.com/developer/article/1395725 | OK HTTP 200 |
| 51 | https://www.grapecity.com.cn/blogs/huozige-infor-erp | OK HTTP 200 |
| 52 | https://download.csdn.net/blog/column/12787182/ | OK HTTP 200 |
| 53 | https://blog.csdn.net/2401_85211680/article/details/139294011 | ERROR HTTP 521 |
| 54 | https://cloud.tencent.com/developer/article/1889346 | OK HTTP 200 |
| 60 | https://www.runsyschina.com | DEAD HTTP 404 |
| 61 | http://www.eiconsulting.cn | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 62 | http://www.shcompass.com | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 73 | https://cloud.tencent.com/developer/user/1550982 | OK HTTP 200 |
| 85 | https://www.infor.cn/ | ERROR TooManyRedirects: Exceeded 30 redirects. |
| 86 | https://www.infor.cn/partners/find-a-partner | OK HTTP 200 |
| 87 | https://www.infor.cn/partners | OK HTTP 200 |
| 88 | https://docs.infor.com/ln/10.7/zh-cn/lnolh/default.html | OK HTTP 200 |

### `docs/china/training.md`（9/14 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 18 | https://cloud.tencent.com/developer/article/1395725 | OK HTTP 200 |
| 19 | https://blog.csdn.net/2401_85211680/article/details/139294011 | ERROR HTTP 521 |
| 20 | https://blog.csdn.net/2401_85211680/article/details/139280173 | ERROR HTTP 521 |
| 21 | https://download.csdn.net/blog/column/12787182/ | OK HTTP 200 |
| 22 | https://www.grapecity.com.cn/blogs/huozige-infor-erp | OK HTTP 200 |
| 28 | https://www.zhihu.com/search?type=content&q=Infor+ERP | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 29 | https://www.zhihu.com/search?type=content&q=ERP+选型 | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 35 | https://cloud.tencent.com/developer/article/1889346 | OK HTTP 200 |
| 36 | https://cloud.tencent.com/developer/user/1550982 | OK HTTP 200 |
| 53 | https://www.douyin.com/search/旺财码农崔文远 | OK HTTP 200 |
| 61 | https://docs.infor.com/ln/10.7/zh-cn/lnolh/default.html | OK HTTP 200 |
| 62 | https://www.infor.cn/ | ERROR TooManyRedirects: Exceeded 30 redirects. |
| 63 | https://www.infor.cn/partners/find-a-partner | OK HTTP 200 |
| 72 | https://www.infor.com/services/ | OK HTTP 200 |

### `docs/china/wechat-groups.md`（8/8 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 42 | https://cloud.tencent.com/developer/user/1550982 | OK HTTP 200 |
| 65 | https://www.e-works.net.cn/ | OK HTTP 200 |
| 78 | https://www.xuanxingbao.com/ | OK HTTP 200 |
| 91 | https://www.36dianping.com/ | OK HTTP 200 |
| 104 | https://www.ruanfujia.com/ | OK HTTP 200 |
| 144 | https://wx.zsxq.com/group/158585844512 | OK HTTP 200 |
| 162 | https://www.douyin.com/search/旺财码农崔文远 | OK HTTP 200 |
| 199 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/issues/new | OK HTTP 200 |

### `docs/competitor/birst-vs-powerbi.md`（2/4 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 149 | https://learn.microsoft.com/power-bi/ | OK HTTP 200 |
| 150 | https://powerbi.microsoft.com/pricing/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 151 | https://docs.infor.com/ | OK HTTP 200 |
| 152 | https://community.powerbi.com/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |

### `docs/competitor/birst-vs-tableau.md`（4/5 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 153 | https://help.tableau.com/ | OK HTTP 200 |
| 154 | https://www.tableau.com/pricing | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 155 | https://docs.infor.com/ | OK HTTP 200 |
| 156 | https://community.tableau.com/ | OK HTTP 200 |
| 157 | https://www.salesforce.com/products/tableau/ | OK HTTP 200 |

### `docs/competitor/hcm-vs-sap-successfactors.md`（4/6 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 118 | https://www.infor.com/solutions/human-capital-management | OK HTTP 200 |
| 119 | https://docs.infor.com/ | OK HTTP 200 |
| 120 | https://community.infor.com/ | OK HTTP 200 |
| 123 | https://www.sap.com/products/human-experience-management.html | DEAD HTTP 404 |
| 124 | https://help.sap.com/docs/SAP_SUCCESSFACTORS | OK HTTP 200 |
| 125 | https://community.sap.com/topics/successfactors | BLOCKED HTTP 403（反爬/权限，需人工确认） |

### `docs/competitor/hcm-vs-workday.md`（5/6 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 118 | https://www.infor.com/solutions/human-capital-management | OK HTTP 200 |
| 119 | https://docs.infor.com/ | OK HTTP 200 |
| 120 | https://community.infor.com/ | OK HTTP 200 |
| 123 | https://www.workday.com/products/human-capital-management | DEAD HTTP 404 |
| 124 | https://community.workday.com/ | OK HTTP 200 |
| 125 | https://community.workday.com/ | OK HTTP 200 |

### `docs/competitor/ln-vs-csi.md`（2/2 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 210 | https://docs.infor.com | OK HTTP 200 |
| 211 | https://www.infor.com/resources | OK HTTP 200 |

### `docs/competitor/ln-vs-digiwin-t100.md`（0/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 120 | https://www.digiwin.com/ | TIMEOUT 连接或读取超时 |

### `docs/competitor/ln-vs-dynamics.md`（2/2 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 136 | https://partner.microsoft.com/ | OK HTTP 200 |
| 138 | https://learn.microsoft.com/dynamics365/ | OK HTTP 200 |

### `docs/competitor/ln-vs-ifs.md`（4/6 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 149 | https://www.infor.com/products/cloudsuite-industrial | OK HTTP 200 |
| 150 | https://www.ifs.com/products/ifs-applications/ | DEAD HTTP 404 |
| 151 | https://support.infor.com | OK HTTP 200 |
| 152 | https://community.ifs.com/ | OK HTTP 200 |
| 153 | https://www.gartner.com/en/insights/erp/magic-quadrant | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 154 | https://docs.ifs.com/ | OK HTTP 200 |

### `docs/competitor/ln-vs-inspur-gs.md`（1/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 122 | https://www.inspur.com/lcjtww/2315499/2318933/2316107/index.html | OK HTTP 200 |

### `docs/competitor/ln-vs-kingdee-xinghan.md`（1/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 118 | https://www.kingdee.com/products/cosmic.html | OK HTTP 200 |

### `docs/competitor/ln-vs-m3.md`（2/2 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 158 | https://docs.infor.com | OK HTTP 200 |
| 159 | https://www.infor.com/resources | OK HTTP 200 |

### `docs/competitor/ln-vs-odoo.md`（2/2 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 133 | https://www.odoo.com/documentation | OK HTTP 200 |
| 134 | https://apps.odoo.com | OK HTTP 200 |

### `docs/competitor/ln-vs-oracle.md`（1/2 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 139 | https://partner.oracle.com/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 141 | https://docs.oracle.com/en/cloud/saas/financials/ | OK HTTP 200 |

### `docs/competitor/ln-vs-qad.md`（2/5 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 126 | https://www.infor.com/products/cloudsuite-industrial | OK HTTP 200 |
| 127 | https://www.qad.com/products/cloud-erp | DEAD HTTP 404 |
| 128 | https://support.infor.com | OK HTTP 200 |
| 129 | https://www.qad.com/community | DEAD HTTP 404 |
| 130 | https://www.gartner.com/en/insights/erp/magic-quadrant | BLOCKED HTTP 403（反爬/权限，需人工确认） |

### `docs/competitor/ln-vs-sage.md`（3/5 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 133 | https://www.infor.com/products/cloudsuite-industrial | OK HTTP 200 |
| 134 | https://www.sage.com/en-us/products/sage-x3/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 135 | https://support.infor.com | OK HTTP 200 |
| 136 | https://www.sagecity.com/ | OK HTTP 200 |
| 137 | https://www.g2.com/products/sage-x3/reviews | BLOCKED HTTP 403（反爬/权限，需人工确认） |

### `docs/competitor/ln-vs-yonyou-nc.md`（0/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 121 | http://yongyou.net.cn/products/nccloud.html | BLOCKED HTTP 403（反爬/权限，需人工确认） |

### `docs/competitor/ln-vs-yonyou-u9.md`（0/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 122 | http://yongyou.net.cn/products/u9cloud.html | BLOCKED HTTP 403（反爬/权限，需人工确认） |

### `docs/competitor/m3-vs-dynamics365.md`（6/6 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 120 | https://www.infor.com/products/m3 | OK HTTP 200 |
| 121 | https://docs.infor.com/ | OK HTTP 200 |
| 122 | https://community.infor.com/ | OK HTTP 200 |
| 125 | https://www.microsoft.com/dynamics365 | OK HTTP 200 |
| 126 | https://learn.microsoft.com/dynamics365/ | OK HTTP 200 |
| 127 | https://community.dynamics.com/ | OK HTTP 200 |

### `docs/competitor/m3-vs-oracle.md`（3/6 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 122 | https://www.infor.com/products/m3 | OK HTTP 200 |
| 123 | https://docs.infor.com/ | OK HTTP 200 |
| 124 | https://community.infor.com/ | OK HTTP 200 |
| 127 | https://www.oracle.com/erp/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 128 | https://docs.oracle.com/en/cloud/saas/erp/ | DEAD HTTP 404 |
| 129 | https://community.oracle.com/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |

### `docs/competitor/wms-vs-blueyonder.md`（4/5 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 121 | https://www.infor.com/products/infor-wms | OK HTTP 200 |
| 122 | https://docs.infor.com/ | OK HTTP 200 |
| 123 | https://community.infor.com/ | OK HTTP 200 |
| 126 | https://blueyonder.com/solutions/warehouse-management/ | OK HTTP 200 |
| 127 | https://community.blueyonder.com/ | NETWORK 网络/代理连接失败 |

### `docs/competitor/wms-vs-manhattan.md`（3/5 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 121 | https://www.infor.com/products/infor-wms | OK HTTP 200 |
| 122 | https://docs.infor.com/ | OK HTTP 200 |
| 123 | https://community.infor.com/ | OK HTTP 200 |
| 126 | https://www.manhattanassociates.com/en-us/solutions/warehouse-management | SSL 证书/SSL 异常 |
| 127 | https://manhattanassociates.com/ | SSL 证书/SSL 异常 |

### `docs/competitor/wms-vs-sap-ewm.md`（4/6 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 121 | https://www.infor.com/products/infor-wms | OK HTTP 200 |
| 122 | https://docs.infor.com/ | OK HTTP 200 |
| 123 | https://community.infor.com/ | OK HTTP 200 |
| 126 | https://www.sap.com/products/extended-warehouse-management.html | DEAD HTTP 404 |
| 127 | https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE | OK HTTP 200 |
| 128 | https://community.sap.com/topics/ewm | BLOCKED HTTP 403（反爬/权限，需人工确认） |

### `docs/consultants/Astral_Consulting.md`（0/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | https://astral-consulting.com/ | TIMEOUT 连接或读取超时 |

### `docs/consultants/Cerca_Technology.md`（1/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | https://www.cercatechnology.com | OK HTTP 200 |

### `docs/consultants/Columbus_Global.md`（1/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | https://www.columbusglobal.com | OK HTTP 200 |

### `docs/consultants/Coserve_Solutions.md`（1/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | https://coservesolutions.com | OK HTTP 200 |

### `docs/consultants/DCKAP.md`（0/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | https://www.dckap.com/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |

### `docs/consultants/Decision_Resources_Inc_DRI.md`（1/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | https://www.decision.com | OK HTTP 200 |

### `docs/consultants/ECL_Group.md`（1/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | https://www.eclgrp.com/ | OK HTTP 200 |

### `docs/consultants/ERP_Research.md`（0/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | https://www.erpresearch.com/ | TIMEOUT 连接或读取超时 |

### `docs/consultants/Finansys.md`（1/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | https://www.finansys.com/ | OK HTTP 200 |

### `docs/consultants/Genesis_Software.md`（1/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | https://genesissoftwares.co.in/ | OK HTTP 200 |

### `docs/consultants/GlobalBaan.md`（1/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | https://globalbaan.com/ | OK HTTP 200 |

### `docs/consultants/GlobalStar_Consulting.md`（1/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | https://www.globalstarconsulting.com/ | OK HTTP 200 |

### `docs/consultants/Godlan_Inc.md`（0/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | https://godlan.com | NETWORK 网络/代理连接失败 |

### `docs/consultants/Godlan_Inc_中国业务_.md`（0/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | https://godlan.com | NETWORK 网络/代理连接失败 |

### `docs/consultants/Guide_Technologies.md`（0/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | https://guidetechnologies.com/ | ERROR HTTP 520 |

### `docs/consultants/InforLogic.md`（1/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | https://inforlogic.com/ | OK HTTP 200 |

### `docs/consultants/Inovium.md`（1/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | https://www.inovium.com/ | OK HTTP 200 |

### `docs/consultants/IT_Works_Recruitment_Europe.md`（0/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | https://www.itworksrec.de/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |

### `docs/consultants/Kalathas_Consulting.md`（1/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | https://kalathasconsulting.com | OK HTTP 200 |

### `docs/consultants/Lightning_ERP.md`（1/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | https://www.lightning-erp.com | OK HTTP 200 |

### `docs/consultants/mashfrog_Group.md`（1/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | https://www.mashfrog.com | OK HTTP 200 |

### `docs/consultants/Maximum_Solution_Consulting_MSC_Group.md`（0/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | https://www.linkedin.com/company/msc-consulting-group | ERROR HTTP 451 |

### `docs/consultants/NestAscend.md`（1/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | https://partners.infor.com | OK HTTP 200 |

### `docs/consultants/Netray.md`（1/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | https://www.netray.co/ | OK HTTP 200 |

### `docs/consultants/NexGen_Technologies_Inc.md`（1/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | https://nexgentech.ai | OK HTTP 200 |

### `docs/consultants/Nogalis.md`（0/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | https://www.nogalis.com/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |

### `docs/consultants/PCG_Services_Providence_Consulting_Group.md`（1/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | https://pcgservices.com | OK HTTP 200 |

### `docs/consultants/RenaissanceTech.md`（1/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | https://renaissancetech.com/ | OK HTTP 200 |

### `docs/consultants/Rockwell_Consults.md`（1/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | https://rockwellconsults.com/ | OK HTTP 200 |

### `docs/consultants/RPI_Consultants.md`（0/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | https://www.rpic.com/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |

### `docs/consultants/Sama_Consulting_Inc.md`（1/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | https://samaconsultinginc.com | OK HTTP 200 |

### `docs/consultants/SolutionX.md`（0/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | https://www.solutionsx.com/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |

### `docs/consultants/Synergy_Resources.md`（0/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | https://synergyresources.net | BLOCKED HTTP 403（反爬/权限，需人工确认） |

### `docs/consultants/Tarento.md`（1/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | https://www.tarento.com/infor/ | OK HTTP 200 |

### `docs/consultants/The_CFO_Club.md`（0/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | https://thecfoclub.com/tools/infor-review/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |

### `docs/consultants/tisheng.md`（0/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 18 | http://tsnt.com.cn | BLOCKED HTTP 403（反爬/权限，需人工确认） |

### `docs/consultants/Visual_South.md`（1/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | https://www.visualsouth.com | OK HTTP 200 |

### `docs/consultants/Xencore_Global_GmbH.md`（1/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | https://www.xencoreglobal.com | OK HTTP 200 |

### `docs/consultants/上海指北电脑有限公司.md`（0/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | http://www.shcompass.com | BLOCKED HTTP 403（反爬/权限，需人工确认） |

### `docs/consultants/拓创数信实业_上海_有限公司.md`（0/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | http://www.eiconsulting.cn | BLOCKED HTTP 403（反爬/权限，需人工确认） |

### `docs/consultants/朝上数信科技_上海_有限公司.md`（0/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | http://www.zhaoshangsoft.cn | BLOCKED HTTP 403（反爬/权限，需人工确认） |

### `docs/consultants/梯升科技发展_合肥_股份有限公司.md`（0/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | http://tsnt.com.cn | BLOCKED HTTP 403（反爬/权限，需人工确认） |

### `docs/consultants/润数信息技术_上海_有限公司.md`（0/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | https://www.runsyschina.com | DEAD HTTP 404 |

### `docs/consultants/班睿信息科技有限公司.md`（1/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | https://www.banray.com.cn | OK HTTP 200 |

### `docs/consultants/领三咨询_上海领三信息科技有限公司_.md`（0/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 17 | http://www.leadsam.com | BLOCKED HTTP 403（反爬/权限，需人工确认） |

### `docs/contact.md`（10/13 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 21 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/issues/new?template=bug-report.md | OK HTTP 200 |
| 22 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/issues/new?template=resource-submission.md | OK HTTP 200 |
| 23 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/issues/new | OK HTTP 200 |
| 28 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/discussions | DEAD HTTP 404 |
| 33 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/pulls | OK HTTP 200 |
| 52 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/issues/new?template=bug-report.md | OK HTTP 200 |
| 63 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/issues/new?template=resource-submission.md | OK HTTP 200 |
| 77 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/issues/new | OK HTTP 200 |
| 98 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/issues/new | OK HTTP 200 |
| 130 | https://twitter.com/cuiwenyuan | TIMEOUT 连接或读取超时 |
| 131 | https://linkedin.com/in/yourprofile | ERROR HTTP 451 |
| 137 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources | OK HTTP 200 |
| 138 | https://cuiwenyuan.github.io/infor-ecosystem-open-resources/ | OK HTTP 200 |

### `docs/contributing.md`（4/6 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 19 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/issues/new?template=feature-request.md | OK HTTP 200 |
| 31 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/issues/new?template=bug-report.md | OK HTTP 200 |
| 78 | https://www.conventionalcommits.org/ | OK HTTP 200 |
| 147 | http://127.0.0.1:8000 | NETWORK 网络/代理连接失败 |
| 254 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/issues | OK HTTP 200 |
| 255 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/discussions | DEAD HTTP 404 |

### `docs/developer/extensions.md`（9/10 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 18 | https://github.com/infor-cloud/xtendm3 | OK HTTP 200 |
| 19 | https://github.com/infor-cloud/xtendm3-extension-examples | OK HTTP 200 |
| 20 | https://github.com/infor-cloud/xtendm3-sdk-java | OK HTTP 200 |
| 21 | https://github.com/infor-cloud/xtendm3-maven-plugin | OK HTTP 200 |
| 22 | https://infor-cloud.github.io/xtendm3/docs/ | DEAD HTTP 404 |
| 23 | https://developer.infor.com/import/xtendm3 | OK HTTP 200 |
| 24 | https://github.com/infor-cloud/acme-corp-extensions | OK HTTP 200 |
| 54 | https://infor-cloud.github.io/xtendm3/docs/examples | OK HTTP 200 |
| 64 | https://docs.infor.com/ln/latest/en-us/lnesolh/lnstudextdg_cl/cover.html | OK HTTP 200 |
| 107 | https://community.infor.com/discussion/25087/installation-instructions-xtendm3-sdk-and-github/p1 | OK HTTP 200 |

### `docs/developer/index.md`（12/12 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 30 | https://developer.infor.com/ | OK HTTP 200 |
| 31 | https://github.com/infor-cloud/ion-api-sdk | OK HTTP 200 |
| 32 | https://schema.infor.com/ | OK HTTP 200 |
| 33 | https://docs.infor.com/ionapi/2021-x/en-us/ionapiag_cloud/default.html | OK HTTP 200 |
| 39 | https://github.com/shubham225/infor-ln-devtools | OK HTTP 200 |
| 40 | https://docs.infor.com/ln/10.4/en-us/lnolh/docs/ln_10.4_devtoolsdg__en-us.pdf | OK HTTP 200 |
| 41 | https://docs.infor.com/ln/latest/en-us/lnesolh/lnstudextdg_cl/cover.html | OK HTTP 200 |
| 42 | https://github.com/cuiwenyuan/infor-bw-dotnet-baanlib | OK HTTP 200 |
| 48 | https://github.com/infor-cloud/xtendm3 | OK HTTP 200 |
| 49 | https://github.com/infor-cloud/xtendm3-extension-examples | OK HTTP 200 |
| 50 | https://github.com/infor-cloud/xtendm3-sdk-java | OK HTTP 200 |
| 51 | https://github.com/infor-cloud/xtendm3-maven-plugin | OK HTTP 200 |

### `docs/developer/ion-api.md`（16/16 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 18 | https://developer.infor.com/ | OK HTTP 200 |
| 19 | https://github.com/infor-cloud/ion-api-sdk | OK HTTP 200 |
| 20 | https://docs.infor.com/ionapi/2021-x/en-us/ionapiag_cloud/default.html | OK HTTP 200 |
| 21 | https://support.infor.com/esknowbase/root/DLPublic/47748/ion_12.0.x_ionopdg_en-us.pdf | OK HTTP 200 |
| 27 | https://schema.infor.com/ | OK HTTP 200 |
| 28 | https://www.netray.co/resources/infor-ion-bod-message-processing | OK HTTP 200 |
| 39 | https://developer.infor.com/ | OK HTTP 200 |
| 40 | https://docs.infor.com/ionapi/2021-x/en-us/ionapiag_cloud/default.html | OK HTTP 200 |
| 46 | https://github.com/infor-cloud/ion-api-sdk | OK HTTP 200 |
| 47 | https://github.com/infor-cloud/m3-h5-sdk | OK HTTP 200 |
| 48 | https://github.com/infor-cloud/infor-mobile-sdk | OK HTTP 200 |
| 58 | https://developer.infor.com/tutorials/ion-api | OK HTTP 200 |
| 59 | https://docs.infor.com/ionapi/2021-x/en-us/ionapiag_cloud/default.html | OK HTTP 200 |
| 60 | https://docs.infor.com/inforos/2024.x/en-us/useradminlib_cloud/default.html | OK HTTP 200 |
| 66 | https://www.netray.co/resources/infor-ion-bod-message-processing | OK HTTP 200 |
| 67 | https://blog.csdn.net/ | OK HTTP 200 |

### `docs/developer/ln-4gl-snippets.md`（11/12 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 16 | https://github.com/shubham225/infor-ln-devtools | OK HTTP 200 |
| 17 | https://docs.infor.com/ln/10.4/en-us/lnolh/docs/ln_10.4_devtoolsdg__en-us.pdf | OK HTTP 200 |
| 18 | https://docs.infor.com/ln/10.4/en-us/lnolh/docs/ln_10.4_devtoolsdg__en-us.pdf | OK HTTP 200 |
| 19 | https://docs.infor.com/ln/10.7/zh-cn/lnolh/help/docs/es_reporting.html | OK HTTP 200 |
| 42 | https://blog.csdn.net/ | OK HTTP 200 |
| 63 | https://github.com/infor-cloud/xtendm3 | OK HTTP 200 |
| 71 | https://api.example.com/v1/data | NETWORK 网络/代理连接失败 |
| 120 | https://cloud.tencent.com/developer/article/1395725 | OK HTTP 200 |
| 121 | https://download.csdn.net/blog/column/12787182/ | OK HTTP 200 |
| 127 | https://docs.infor.com/ln/10.7/zh-cn/lnolh/default.html | OK HTTP 200 |
| 128 | https://docs.infor.com/ln/10.4/en-us/lnolh/docs/ln_10.4_devtoolsdg__en-us.pdf | OK HTTP 200 |
| 129 | https://docs.infor.com/ln/10.7/zh-cn/lnolh/help/docs/es_reporting.html | OK HTTP 200 |

### `docs/developer/open-source.md`（20/21 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 18 | https://github.com/infor-cloud/xtendm3 | OK HTTP 200 |
| 19 | https://github.com/infor-cloud/xtendm3-extension-examples | OK HTTP 200 |
| 20 | https://github.com/infor-cloud/xtendm3-sdk-java | OK HTTP 200 |
| 21 | https://github.com/infor-cloud/xtendm3-maven-plugin | OK HTTP 200 |
| 22 | https://github.com/infor-cloud/acme-corp-extensions | OK HTTP 200 |
| 28 | https://github.com/infor-cloud/ion-api-sdk | OK HTTP 200 |
| 29 | https://github.com/infor-cloud/m3-h5-sdk | OK HTTP 200 |
| 30 | https://github.com/infor-cloud/infor-mobile-sdk | OK HTTP 200 |
| 36 | https://github.com/infor-cloud/cloud-store | OK HTTP 200 |
| 37 | https://github.com/infor-cloud/supply-chain-insights | OK HTTP 200 |
| 38 | https://github.com/infor-cloud/lemur | OK HTTP 200 |
| 40 | https://github.com/infor-cloud | OK HTTP 200 |
| 50 | https://github.com/maharhoshi/InforLN | OK HTTP 200 |
| 51 | https://github.com/pavanthota97/INFOR-LN | OK HTTP 200 |
| 52 | https://github.com/shubham225/infor-ln-devtools | OK HTTP 200 |
| 53 | https://github.com/cuiwenyuan/infor-bw-dotnet-baanlib | OK HTTP 200 |
| 59 | https://github.com/search?q=infor+m3&type=repositories | OK HTTP 200 |
| 65 | https://github.com/search?q=infor+ion+api&type=repositories | OK HTTP 200 |
| 83 | https://github.com/cuiwenyuan/infor-bw-dotnet-baanlib | OK HTTP 200 |
| 118 | https://your-tenant.infor.com | NETWORK 网络/代理连接失败 |
| 137 | https://developer.infor.com/ | OK HTTP 200 |

### `docs/developer/so-qna.md`（2/33 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 16 | https://stackoverflow.com/questions/tagged/baan | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 17 | https://stackoverflow.com/questions/tagged/infor-ln | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 18 | https://stackoverflow.com/questions/tagged/infor-m3 | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 19 | https://stackoverflow.com/questions/tagged/infor-ion | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 20 | https://stackoverflow.com/questions/tagged/infor-wms | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 30 | https://stackoverflow.com/questions/tagged/baan+or+infor-ln | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 31 | https://stackoverflow.com/questions/tagged/baan+migration | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 32 | https://stackoverflow.com/questions/tagged/infor-ln+dal | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 33 | https://stackoverflow.com/questions/tagged/infor-ln+web-service | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 34 | https://stackoverflow.com/questions/tagged/infor-ln+extension | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 40 | https://stackoverflow.com/questions/tagged/infor-m3+xtendm3 | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 41 | https://stackoverflow.com/questions/tagged/infor-m3+api | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 42 | https://stackoverflow.com/questions/tagged/infor-m3+h5 | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 48 | https://stackoverflow.com/questions/tagged/infor-ion+oauth2 | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 49 | https://stackoverflow.com/questions/tagged/infor-ion+bod | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 50 | https://stackoverflow.com/questions/tagged/infor-ion+workflow | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 56 | https://stackoverflow.com/questions/tagged/infor-wms+rest | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 57 | https://stackoverflow.com/questions/tagged/infor-wms+wave | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 65 | https://stackoverflow.com/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 66 | https://stackoverflow.com/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 67 | https://stackoverflow.com/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 71 | https://stackoverflow.com/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 72 | https://stackoverflow.com/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 73 | https://stackoverflow.com/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 77 | https://stackoverflow.com/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 78 | https://stackoverflow.com/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 79 | https://stackoverflow.com/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 83 | https://stackoverflow.com/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 84 | https://stackoverflow.com/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 85 | https://stackoverflow.com/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 109 | https://community.infor.com/ | OK HTTP 200 |
| 110 | https://www.reddit.com/r/ERP/ | SSL 证书/SSL 异常 |
| 111 | https://blog.csdn.net/ | OK HTTP 200 |

### `docs/developer/vscode-plugins.md`（12/12 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 16 | https://marketplace.visualstudio.com/publishers/InforBaaS | OK HTTP 200 |
| 37 | https://marketplace.visualstudio.com/items?itemName=InforBaaS.baascore | OK HTTP 200 |
| 45 | https://marketplace.visualstudio.com/publishers/perjesid1 | OK HTTP 200 |
| 64 | https://marketplace.visualstudio.com/items?itemName=perjesid1.ln-constraint-language-support | OK HTTP 200 |
| 70 | https://marketplace.visualstudio.com/publishers/jeffersyuan | OK HTTP 200 |
| 87 | https://marketplace.visualstudio.com/items?itemName=jeffersyuan.baan | OK HTTP 200 |
| 93 | https://github.com/shubham225 | OK HTTP 200 |
| 113 | https://github.com/shubham225/infor-ln-devtools | OK HTTP 200 |
| 121 | https://marketplace.visualstudio.com/publishers/gs-spago | OK HTTP 200 |
| 142 | https://marketplace.visualstudio.com/items?itemName=gs-spago.imsserverv3 | OK HTTP 200 |
| 177 | https://github.com/shubham225/infor-ln-devtools.git | OK HTTP 200 |
| 208 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/issues | OK HTTP 200 |

### `docs/ecosystem/data-flow.md`（2/2 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 220 | https://docs.infor.com/birst/ | OK HTTP 200 |
| 231 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/issues | OK HTTP 200 |

### `docs/ecosystem/index.md`（4/4 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 330 | https://docs.infor.com/os/ | OK HTTP 200 |
| 331 | https://docs.infor.com/ion/ | OK HTTP 200 |
| 332 | https://docs.infor.com/birst/ | OK HTTP 200 |
| 344 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/issues | OK HTTP 200 |

### `docs/ecosystem/ion-integration.md`（3/3 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 55 | https://www.infor.com/industries | OK HTTP 200 |
| 250 | https://docs.infor.com/ion/ | OK HTTP 200 |
| 261 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/issues | OK HTTP 200 |

### `docs/index.md`（5/6 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 148 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/issues/new | OK HTTP 200 |
| 149 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/pulls | OK HTTP 200 |
| 231 | https://infor-ecosystem-open-resources.cuiwenyuan.cn/ | OK HTTP 200 |
| 547 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/issues | OK HTTP 200 |
| 548 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/discussions | DEAD HTTP 404 |
| 564 | https://creativecommons.org/licenses/by-sa/4.0/ | OK HTTP 200 |

### `docs/products/by-platform/index.md`（4/4 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 150 | https://github.com/infor-cloud/xtendm3 | OK HTTP 200 |
| 172 | https://github.com/infor-cloud/m3-h5-sdk | OK HTTP 200 |
| 182 | https://github.com/infor-cloud/ion-api-sdk | OK HTTP 200 |
| 220 | https://github.com/infor-cloud | OK HTTP 200 |

### `docs/resources/blogs.md`（59/87 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 18 | https://reinforcetech.com/blog/ | OK HTTP 200 |
| 19 | https://integratek.io/blog | OK HTTP 200 |
| 20 | https://datixinc.com/infor-syteline-cloudsuite-industrial-blogs/ | OK HTTP 200 |
| 21 | https://www.suretysystems.com/insights/ | OK HTTP 200 |
| 22 | https://www.crossroadsrmc.com/Resources/Infor-ERP-Tips-News/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 23 | https://www.nogalis.com/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 24 | https://doppiogroup.com/insights/ | OK HTTP 200 |
| 25 | https://samaintegrations.com/a-beginners-guide-to-infor-ion-integrations/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 26 | https://fortude.co/blog/ | OK HTTP 200 |
| 27 | https://www.netray.co/resources/ | OK HTTP 200 |
| 28 | https://www.dckap.com/blog/infor-integration/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 29 | https://www.erpresearch.com/ | TIMEOUT 连接或读取超时 |
| 30 | https://samaconsultinginc.com/blogs/ | DEAD HTTP 404 |
| 31 | https://www.rpic.com/podcasts/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 32 | https://www.suretysystems.com/insights/infor-developer-portal/ | OK HTTP 200 |
| 33 | https://www.erpresearch.com/ | TIMEOUT 连接或读取超时 |
| 39 | https://sanyukta-888.medium.com/a-kick-start-guide-to-build-a-custom-api-with-infor-xtend-m3-in-a-multi-tenant-environment-55168ca55849 | TIMEOUT 连接或读取超时 |
| 47 | https://playbook.fullonbaan.com/ | OK HTTP 200 |
| 48 | https://home.fullonbaan.com/ | OK HTTP 200 |
| 49 | https://training.fullonbaan.com/ | OK HTTP 200 |
| 50 | https://infor-cloud.github.io/xtendm3/docs/documentation | OK HTTP 200 |
| 58 | https://developer.infor.com/ | OK HTTP 200 |
| 59 | https://github.com/infor-cloud | OK HTTP 200 |
| 60 | https://github.com/infor-cloud/m3-h5-sdk | OK HTTP 200 |
| 61 | https://github.com/infor-cloud/xtendm3 | OK HTTP 200 |
| 62 | https://github.com/infor-cloud/ion-api-sdk | OK HTTP 200 |
| 63 | https://www.netray.co/resources/infor-m3-api-toolkit-development | OK HTTP 200 |
| 64 | https://fortude.co/blog/how-to-build-web-applications-for-infor-m3-web-sdk-and-odin-framework/ | OK HTTP 200 |
| 72 | https://www.infor.com/customer-success/education | OK HTTP 200 |
| 73 | https://www.infor.cn/resources/erp-demo-video | OK HTTP 200 |
| 74 | https://www.visualsouth.com/blog/infor-erp-training | OK HTTP 200 |
| 75 | https://www.visualsouth.com/blog/syteline-training | OK HTTP 200 |
| 76 | https://community.infor.com/discussion/11537/how-to-demos-videos/p1 | OK HTTP 200 |
| 84 | https://space.bilibili.com/1323981389/channel/series | OK HTTP 200 |
| 85 | https://www.bilibili.com/cheese/play/ss60487 | OK HTTP 200 |
| 86 | https://www.bilibili.com/cheese/play/ss33428 | OK HTTP 200 |
| 87 | https://space.bilibili.com/692559687/channel/series | OK HTTP 200 |
| 89 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/issues/new | OK HTTP 200 |
| 97 | https://wx.zsxq.com/group/158585844512 | OK HTTP 200 |
| 98 | https://cloud.tencent.com/developer/article/1395725 | OK HTTP 200 |
| 99 | https://cloud.tencent.com/developer/article/1395514 | OK HTTP 200 |
| 100 | https://www.douyin.com/search/Infor%E8%BD%AF%E4%BB%B6%E6%80%8E%E4%B9%88%E5%AE%89%E8%A3%85 | OK HTTP 200 |
| 110 | https://eduportal.infor.com/education/Tutorials | OK HTTP 200 |
| 111 | https://training.hpo.inforcloudsuite.com/ | OK HTTP 200 |
| 112 | https://manufacturing-erp-videos-infor-ln-cloudsuite-manufacturing.hubs.vidyard.com/ | OK HTTP 200 |
| 120 | https://community.infor.com/ | OK HTTP 200 |
| 121 | https://www.lawsonguru.com/ | OK HTTP 200 |
| 122 | https://lawsontalk.com/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 123 | https://m3uga.workoutloud.com/ | OK HTTP 200 |
| 124 | https://stackoverflow.com/questions/tagged/baan | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 125 | https://stackoverflow.com/questions/tagged/infor-ln | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 133 | https://blog.csdn.net/2401_85211680/article/details/139280173 | ERROR HTTP 521 |
| 134 | https://blog.csdn.net/2401_85211680/article/details/139294011 | ERROR HTTP 521 |
| 135 | https://cloud.tencent.com/developer/article/1395725 | OK HTTP 200 |
| 136 | https://zhuanlan.zhihu.com/p/1978771197283043103 | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 137 | https://zhuanlan.zhihu.com/p/357605915 | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 138 | https://blog.csdn.net/azdong/article/details/107005290 | ERROR HTTP 521 |
| 139 | https://www.jiandaoyun.com/nblog/112443/ | OK HTTP 200 |
| 140 | https://zhuanlan.zhihu.com/p/104421828 | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 148 | https://www.grapecity.com.cn/blogs/huozige-infor-erp | OK HTTP 200 |
| 149 | https://download.csdn.net/blog/column/12787182/ | OK HTTP 200 |
| 150 | https://cloud.tencent.com/developer/article/1889346 | OK HTTP 200 |
| 151 | https://www.jiandaoyun.com/blog/article/1348878/ | OK HTTP 200 |
| 159 | https://www.gartner.com/reviews/market/cloud-erp-for-product-centric-enterprises/vendor/infor | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 160 | https://www.itqlick.com/infor-erp | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 161 | https://softwarereview.com/infor-cloud-erp | OK HTTP 200 |
| 169 | https://docs.infor.com/en-us | OK HTTP 200 |
| 170 | https://docs.infor.com/zh-cn/ | OK HTTP 200 |
| 171 | https://docs.infor.com/ln/10.7/en-us/lnolh/default.html | OK HTTP 200 |
| 172 | https://docs.infor.com/birst/2024.x/en-us/birstdataandmodels/IntroAndGetStart/Introduction.html | OK HTTP 200 |
| 173 | https://support.infor.com/esknowbase/root/DLPublic/47748/ion_12.0.x_ionopdg_en-us.pdf | OK HTTP 200 |
| 181 | https://www.rpic.com/podcasts/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 182 | https://www.crossroadsrmc.com/Resources/Infor-ERP-Tips-News/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 190 | https://www.audible.com/podcast/Leaders-in-ERP-Soma-Somasundaram-President-CTO-Infor-The-ERP-Advisor-Podcast-Episode-114/B0F76MHPB4 | OK HTTP 200 |
| 191 | https://www.panorama-consulting.com/resource-center/on-demand-erp-webinars/manufacturing-erp-vendor-spotlight-infor-m3/ | OK HTTP 200 |
| 192 | https://www.infor.com/resources/infor-klas-podcast | OK HTTP 200 |
| 200 | https://www.gartner.com/reviews/market/cloud-erp-for-product-centric-enterprises/vendor/infor | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 201 | https://thecfoclub.com/tools/infor-review/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 202 | https://www.itqlick.com/infor-erp | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 203 | https://softwarereview.com/infor-cloud-erp | OK HTTP 200 |
| 204 | https://www.erpresearch.com/compare/oracle-vs-infor | TIMEOUT 连接或读取超时 |
| 212 | https://www.grapecity.com.cn/blogs/huozige-infor-erp | OK HTTP 200 |
| 213 | https://download.csdn.net/blog/column/12787182/ | OK HTTP 200 |
| 214 | https://download.csdn.net/blog/column/12787182/142907922 | ERROR HTTP 521 |
| 215 | https://docs.infor.com/ln/10.5/zh-cn/lnolh/help/docs/es_devtools.html | OK HTTP 200 |
| 216 | https://docs.infor.com/ln/2024.x/zh-cn/lnolh/ffog/fftoolstools_ff_application_development.html | OK HTTP 200 |
| 254 | https://github.com/yourusername/infor-ecosystem-nav/issues | DEAD HTTP 404 |

### `docs/resources/case-studies.md`（12/18 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 32 | https://www.infor.cn/customer-stories | OK HTTP 200 |
| 33 | https://www.infor.com/customer-stories | OK HTTP 200 |
| 34 | https://www.infor.com/customer-stories | OK HTTP 200 |
| 40 | https://www.featuredcustomers.com/vendor/infor/case-studies | BLOCKED HTTP 429（限流，需人工确认） |
| 41 | https://www.casestudies.com/company/infor | BLOCKED HTTP 429（限流，需人工确认） |
| 42 | https://www.appsruntheworld.com/customers-database/vendors/view/Infor | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 43 | https://www.technologyevaluation.com/publications/v/infor-12888/c/erp | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 53 | https://www.infor.cn/resources/improving-parts-accuracy-with-ai | OK HTTP 200 |
| 54 | https://www.featuredcustomers.com/ | BLOCKED HTTP 429（限流，需人工确认） |
| 60 | https://www.infor.com/customer-stories | OK HTTP 200 |
| 66 | https://www.infor.com/customer-stories | OK HTTP 200 |
| 72 | https://www.infor.com/customer-stories | OK HTTP 200 |
| 78 | https://sunsystems.co.uk/blog/ | OK HTTP 200 |
| 86 | https://www.infor.com/contact | OK HTTP 200 |
| 87 | https://www.infor.com/customer-stories | OK HTTP 200 |
| 88 | https://www.g2.com/products/infor-cloudsuite-industrial/reviews | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 89 | https://www.infor.com/products/infor-wms | OK HTTP 200 |
| 106 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/issues | OK HTTP 200 |

### `docs/resources/certification-guide.md`（15/16 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 39 | https://education.infor.com/ | OK HTTP 200 |
| 40 | https://training.fullonbaan.com/ | OK HTTP 200 |
| 41 | https://blog.csdn.net/ | OK HTTP 200 |
| 60 | https://education.infor.com/ | OK HTTP 200 |
| 61 | https://www.columbusglobal.com/ | OK HTTP 200 |
| 62 | https://www.mashfrog.com/ | OK HTTP 200 |
| 81 | https://godlan.com/ | NETWORK 网络/代理连接失败 |
| 82 | https://www.visualsouth.com/ | OK HTTP 200 |
| 132 | https://community.infor.com/ | OK HTTP 200 |
| 133 | https://erpcommunity.com/ | OK HTTP 200 |
| 134 | https://www.linkedin.com/ | OK HTTP 200 |
| 142 | https://education.infor.com/ | OK HTTP 200 |
| 143 | https://www.infor.com/services | OK HTTP 200 |
| 144 | https://www.infor.com/services | OK HTTP 200 |
| 145 | https://developer.infor.com/ | OK HTTP 200 |
| 162 | https://education.infor.com/ | OK HTTP 200 |

### `docs/resources/consultants.md`（27/48 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 31 | https://godlan.com | NETWORK 网络/代理连接失败 |
| 45 | https://www.decision.com | OK HTTP 200 |
| 59 | https://www.visualsouth.com | OK HTTP 200 |
| 73 | https://samaconsultinginc.com | OK HTTP 200 |
| 86 | https://pcgservices.com | OK HTTP 200 |
| 100 | https://nexgentech.ai | OK HTTP 200 |
| 125 | https://guidetechnologies.com/ | ERROR HTTP 520 |
| 137 | https://www.rpic.com/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 161 | https://www.nogalis.com/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 173 | https://www.solutionsx.com/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 184 | https://renaissancetech.com/ | OK HTTP 200 |
| 196 | https://inforlogic.com/ | OK HTTP 200 |
| 208 | https://astral-consulting.com/ | TIMEOUT 连接或读取超时 |
| 220 | https://www.inovium.com/ | OK HTTP 200 |
| 232 | https://www.dckap.com/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 244 | https://www.netray.co/ | OK HTTP 200 |
| 256 | https://rockwellconsults.com/ | OK HTTP 200 |
| 268 | https://www.xencoreglobal.com | OK HTTP 200 |
| 284 | https://www.finansys.com/ | OK HTTP 200 |
| 297 | https://www.eclgrp.com/ | OK HTTP 200 |
| 310 | https://www.columbusglobal.com | OK HTTP 200 |
| 324 | https://www.lightning-erp.com | OK HTTP 200 |
| 338 | https://www.mashfrog.com | OK HTTP 200 |
| 352 | https://www.linkedin.com/company/msc-consulting-group | ERROR HTTP 451 |
| 365 | https://www.globalstarconsulting.com/ | OK HTTP 200 |
| 376 | https://www.itworksrec.de/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 389 | https://www.tarento.com/infor/ | OK HTTP 200 |
| 400 | https://coservesolutions.com | OK HTTP 200 |
| 427 | https://partners.infor.com | OK HTTP 200 |
| 452 | https://genesissoftwares.co.in/ | OK HTTP 200 |
| 463 | https://globalbaan.com/ | OK HTTP 200 |
| 477 | https://www.runsyschina.com | DEAD HTTP 404 |
| 493 | http://www.eiconsulting.cn | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 505 | http://www.shcompass.com | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 517 | http://tsnt.com.cn | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 533 | http://www.leadsam.com | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 548 | https://www.banray.com.cn | OK HTTP 200 |
| 562 | http://www.zhaoshangsoft.cn | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 577 | https://godlan.com | NETWORK 网络/代理连接失败 |
| 664 | https://www.cercatechnology.com | OK HTTP 200 |
| 675 | https://synergyresources.net | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 684 | https://kalathasconsulting.com | OK HTTP 200 |
| 697 | https://www.erpresearch.com/ | TIMEOUT 连接或读取超时 |
| 709 | https://thecfoclub.com/tools/infor-review/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 737 | https://www.infor.com/partners/find-a-partner | OK HTTP 200 |
| 738 | https://partners.infor.com/ | OK HTTP 200 |
| 739 | https://www.g2.com/categories/infor-channel-partners | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 740 | https://clutch.co/it-services/erp/infor | BLOCKED HTTP 403（反爬/权限，需人工确认） |

### `docs/resources/forums.md`（40/58 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 28 | https://community.infor.com/ | OK HTTP 200 |
| 29 | https://community.infor.com/group/83-ln-erp-customer-community | OK HTTP 200 |
| 30 | https://community.infor.com/categories/user-groups/p1 | OK HTTP 200 |
| 93 | https://community.infor.com/categories/velocity-suite | OK HTTP 200 |
| 94 | https://community.infor.com/discussion/35887/welcome-to-the-velocity-suite-forum | OK HTTP 200 |
| 127 | https://www.lnnaug.org/ | OK HTTP 200 |
| 128 | https://www.linkedin.com/company/ln-north-america-user-group/ | ERROR HTTP 451 |
| 130 | https://baanrepo.vercel.app | TIMEOUT 连接或读取超时 |
| 143 | https://lnnaug.memberclicks.net/join | OK HTTP 200 |
| 167 | https://lgug.workoutloud.com/Event/western-infor-user-group-fall-conference | OK HTTP 200 |
| 168 | https://community.infor.com/discussion/30959/western-infor-user-group-wiug-conference-sept-30-oct-1-2025/p1 | OK HTTP 200 |
| 172 | https://community.infor.com/events/2286-western-infor-user-group-conference | OK HTTP 200 |
| 195 | https://community.infor.com/events/2310-southwest-user-group | OK HTTP 200 |
| 199 | https://community.infor.com/events/2310-southwest-user-group | OK HTTP 200 |
| 226 | https://m3ua.org.uk/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 252 | https://club-u-m3-france.assoconnect.com/ | OK HTTP 200 |
| 253 | https://www.facebook.com/profile.php?id=100089594634852 | SSL 证书/SSL 异常 |
| 254 | https://linkedin.com/groups/3875862/?_l=fr | ERROR HTTP 451 |
| 255 | https://instagram.com/clubum3france/ | TIMEOUT 连接或读取超时 |
| 256 | https://club-u-m3-france.assoconnect.com/page/2164139-coordonnees-contact | OK HTTP 200 |
| 299 | https://erpcommunity.com/groups/infor | OK HTTP 200 |
| 300 | https://erpcommunity.com/main/authorization/signin?target=https%3A%2F%2Ferpcommunity.com%2Fgroups%2Finfor%3Djoin | OK HTTP 200 |
| 340 | https://www.theusergroup.org/ | OK HTTP 200 |
| 341 | https://login.theusergroup.org/general/register_member_type.asp | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 342 | https://community.theusergroup.org/api/1/auth/tug | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 390 | https://www.theusergroup.org/membership-plans | DEAD HTTP 404 |
| 423 | https://www.lawsonguru.com/ | OK HTTP 200 |
| 424 | https://www.lawsonguru.com/forums/erp/infor-erp/ | OK HTTP 200 |
| 425 | https://www.lawsonguru.com/SignUp | OK HTTP 200 |
| 426 | https://www.lawsonguru.com/Login | OK HTTP 200 |
| 531 | https://ibmi.workoutloud.com/ | OK HTTP 200 |
| 610 | https://www.visualsouth.com/blog/ | OK HTTP 200 |
| 611 | https://www.visualsouth.com/blog/infor-erp-training | OK HTTP 200 |
| 656 | https://eduportal.infor.com/ | OK HTTP 200 |
| 657 | https://eduportal.infor.com/trainingcatalog/LN-Course-Catalog-Page | OK HTTP 200 |
| 721 | https://m3uga.org/ | OK HTTP 200 |
| 722 | https://m3uga.workoutloud.com/ | OK HTTP 200 |
| 723 | https://www.linkedin.com/groups/3944848/ | ERROR HTTP 451 |
| 765 | https://www.sytelineusers.com/ | OK HTTP 200 |
| 766 | https://www.linkedin.com/groups/3774019 | ERROR HTTP 451 |
| 821 | https://www.sytelineusernetwork.com/ | OK HTTP 200 |
| 877 | https://lgug.workoutloud.com/Group-List | OK HTTP 200 |
| 928 | https://originalsoftware.com/applications/infor/community/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 953 | https://www.linkedin.com/showcase/infor-partner-network | ERROR HTTP 451 |
| 980 | https://www.reddit.com/r/ERP/ | SSL 证书/SSL 异常 |
| 1003 | https://www.reddit.com/r/manufacturing/ | NETWORK 网络/代理连接失败 |
| 1030 | https://bbs.csdn.net/forums/ERP | OK HTTP 200 |
| 1053 | https://www.zhihu.com/topic/19624662 | OK HTTP 200 |
| 1076 | https://cloud.tencent.com/developer | OK HTTP 200 |
| 1077 | https://cloud.tencent.com/developer/search?q=Infor | OK HTTP 200 |
| 1100 | https://community.infor.com/categories/human-capital-management/p1 | OK HTTP 200 |
| 1123 | https://community.infor.com/categories/mes/p1 | OK HTTP 200 |
| 1146 | https://community.infor.com/categories/landmark-development/p1 | OK HTTP 200 |
| 1169 | https://community.infor.com/group/353-imun-m3-user-network-asia-pacific | OK HTTP 200 |
| 1192 | https://community.infor.com/group/350-wms-latam-user-group | OK HTTP 200 |
| 1221 | https://www.rpic.com/downloads/2026-infor-community-survey-results-takeaways/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 1222 | https://www.rpic.com/wp-content/uploads/2026/02/RPI-Infor-Community-Insights-Infographic-2026.pdf | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 1258 | https://github.com/yourusername/infor-ecosystem-nav/issues/new?template=feature-request.md | DEAD HTTP 404 |

### `docs/resources/glossary.md`（1/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 216 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/issues/new | OK HTTP 200 |

### `docs/resources/hot-keywords.md`（1/2 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 123 | https://www.google.com/search?q= | SSL 证书/SSL 异常 |
| 124 | https://www.bing.com/search?q= | OK HTTP 200 |

### `docs/resources/infor-lineage-acquisitions.md`（54/101 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 24 | http://www.digital-times.com.cn/13936.html | OK HTTP 200 |
| 36 | https://www.infor.com/news/infor-celebrates-20-years-industry-first-industry-always | OK HTTP 200 |
| 36 | https://en.wikipedia.org/wiki/Infor | TIMEOUT 连接或读取超时 |
| 37 | https://en.wikipedia.org/wiki/Infor | TIMEOUT 连接或读取超时 |
| 38 | https://www.infor.com/news/infor-celebrates-20-years-industry-first-industry-always | OK HTTP 200 |
| 39 | https://www.infor.com/news/infor-celebrates-20-years-industry-first-industry-always | OK HTTP 200 |
| 39 | https://en.wikipedia.org/wiki/Infor | TIMEOUT 连接或读取超时 |
| 40 | https://en.wikipedia.org/wiki/Infor | TIMEOUT 连接或读取超时 |
| 40 | https://www.ewweb.com/business-management/e-biz/article/20919634/software-shake-up | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 40 | https://ised-isde.canada.ca/cipo/trademark-search/1055918?lang=eng&langUrl=%3Flang%3Dfre | OK HTTP 200 |
| 41 | https://www.infor.com/news/infor-celebrates-20-years-industry-first-industry-always | OK HTTP 200 |
| 41 | https://en.wikipedia.org/wiki/Infor_XA | TIMEOUT 连接或读取超时 |
| 41 | https://en.wikipedia.org/wiki/Infor | TIMEOUT 连接或读取超时 |
| 41 | https://wiki.mbalib.com/wiki/Infor%E5%85%AC%E5%8F%B8 | OK HTTP 200 |
| 42 | https://en.wikipedia.org/wiki/Infor | TIMEOUT 连接或读取超时 |
| 42 | https://wiki.mbalib.com/wiki/Infor%E5%85%AC%E5%8F%B8 | OK HTTP 200 |
| 42 | https://m.e-works.net.cn/interview/leader_173.htm | OK HTTP 200 |
| 43 | https://en.wikipedia.org/wiki/Infor | TIMEOUT 连接或读取超时 |
| 44 | https://www.infor.com/news/infor-celebrates-20-years-industry-first-industry-always | OK HTTP 200 |
| 44 | https://www.infor.com/solutions/erp/ln | OK HTTP 200 |
| 44 | https://en.wikipedia.org/wiki/Infor | TIMEOUT 连接或读取超时 |
| 45 | https://www.sec.gov/Archives/edgar/data/938481/000119312506001715/dex994.htm | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 45 | https://en.wikipedia.org/wiki/Infor | TIMEOUT 连接或读取超时 |
| 46 | https://en.wikipedia.org/wiki/Infor | TIMEOUT 连接或读取超时 |
| 47 | https://www.infor.com/news/infor-celebrates-20-years-industry-first-industry-always | OK HTTP 200 |
| 47 | https://en.wikipedia.org/wiki/Infor | TIMEOUT 连接或读取超时 |
| 48 | https://www.infor.com/news/infor-celebrates-20-years-industry-first-industry-always | OK HTTP 200 |
| 48 | https://www.infor.com/about | OK HTTP 200 |
| 54 | https://www.infor.com/news/infor-celebrates-20-years-industry-first-industry-always | OK HTTP 200 |
| 54 | https://en.wikipedia.org/wiki/Infor | TIMEOUT 连接或读取超时 |
| 55 | https://www.sec.gov/Archives/edgar/data/1344632/000115752310000080/a6135274ex99_1.htm | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 56 | https://www.infor.com/news/infor-celebrates-20-years-industry-first-industry-always | OK HTTP 200 |
| 56 | https://www.infor.com/solutions/erp/m3 | OK HTTP 200 |
| 56 | https://www.sec.gov/Archives/edgar/data/1556148/000119312512423442/d423454d10q.htm | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 56 | https://en.wikipedia.org/wiki/Infor | TIMEOUT 连接或读取超时 |
| 57 | https://en.wikipedia.org/wiki/Infor | TIMEOUT 连接或读取超时 |
| 58 | https://www.infor.com/news/infor-celebrates-20-years-industry-first-industry-always | OK HTTP 200 |
| 58 | https://en.wikipedia.org/wiki/Infor | TIMEOUT 连接或读取超时 |
| 59 | https://www.infor.com/news/infor-celebrates-20-years-industry-first-industry-always | OK HTTP 200 |
| 59 | https://www.infor.com/about | OK HTTP 200 |
| 60 | https://www.infor.com/news/infor-celebrates-20-years-industry-first-industry-always | OK HTTP 200 |
| 60 | https://en.wikipedia.org/wiki/Infor | TIMEOUT 连接或读取超时 |
| 61 | https://www.infor.com/news/infor-celebrates-20-years-industry-first-industry-always | OK HTTP 200 |
| 61 | https://en.wikipedia.org/wiki/Infor | TIMEOUT 连接或读取超时 |
| 62 | https://en.wikipedia.org/wiki/Infor | TIMEOUT 连接或读取超时 |
| 63 | https://www.infor.com/news/infor-celebrates-20-years-industry-first-industry-always | OK HTTP 200 |
| 63 | https://en.wikipedia.org/wiki/Infor | TIMEOUT 连接或读取超时 |
| 64 | https://www.infor.com/news/infor-celebrates-20-years-industry-first-industry-always | OK HTTP 200 |
| 64 | https://www.infor.cn/about | OK HTTP 200 |
| 64 | https://en.wikipedia.org/wiki/Infor | TIMEOUT 连接或读取超时 |
| 65 | https://en.wikipedia.org/wiki/Infor | TIMEOUT 连接或读取超时 |
| 66 | https://www.infor.com/news/infor-celebrates-20-years-industry-first-industry-always | OK HTTP 200 |
| 66 | https://www.infor.com/about | OK HTTP 200 |
| 66 | https://en.wikipedia.org/wiki/Infor | TIMEOUT 连接或读取超时 |
| 72 | https://www.infor.com/news/koch-industries-completes-infor-acquisition | OK HTTP 200 |
| 72 | https://www.infor.cn/news/koch-industries-completes-infor-acquisition | OK HTTP 200 |
| 72 | https://www.sec.gov/Archives/edgar/data/1556148/000119312520099046/d904977dex991.htm | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 72 | https://en.wikipedia.org/wiki/Infor | TIMEOUT 连接或读取超时 |
| 73 | https://hexagon.com/about/news-media/press-releases/1931040/hexagon-to-acquire-infors-eam-business-and-form-a-broader-strategic-relationship-with-infor-and-koch | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 73 | https://hexagon.com/about/news-media/press-releases/1951921/hexagon-completes-the-acquisition-of-infors-eam-business-and-has-resolved-on-an-issue-in-kind | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 73 | https://visualk.com/maintenance/infor-agrees-to-sell-its-eam-business-to-hexagon-ab-and-form-strategic-relationship/ | OK HTTP 200 |
| 74 | https://www.infor.com/mea/news/infor-acquires-lighthouse-systems | OK HTTP 200 |
| 75 | https://www.infor.com/news/infor-celebrates-20-years-industry-first-industry-always | OK HTTP 200 |
| 76 | https://www.infor.com/zh-tw/news?product=cloudsuite-distribution-enterprise | OK HTTP 200 |
| 77 | https://www.infor.com/news/press-release-infor-acquires-acumen-and-albanero | OK HTTP 200 |
| 78 | https://en.wikipedia.org/wiki/Infor | TIMEOUT 连接或读取超时 |
| 133 | https://en.wikipedia.org/wiki/Baan_Corporation | TIMEOUT 连接或读取超时 |
| 166 | https://en.wikipedia.org/wiki/Infor_XA | TIMEOUT 连接或读取超时 |
| 167 | https://en.wikipedia.org/wiki/Baan_Corporation | TIMEOUT 连接或读取超时 |
| 168 | https://www.lillyworks.com/blog/from-ibm-to-lillyworks-an-evolution/ | OK HTTP 200 |
| 168 | https://ised-isde.canada.ca/cipo/trademark-search/1055918?lang=eng&langUrl=%3Flang%3Dfre | OK HTTP 200 |
| 169 | https://hexagon.com/about/news-media/press-releases/1951921/hexagon-completes-the-acquisition-of-infors-eam-business-and-has-resolved-on-an-issue-in-kind | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 170 | https://www.sec.gov/Archives/edgar/data/1344632/000115752310000080/a6135274ex99_1.htm | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 172 | https://www.erpadvisorsgroup.com/blog/infor-sx.e-roadmap-to-cloudsuite-distribution | OK HTTP 200 |
| 174 | https://www.itjungle.com/2022/05/25/why-infors-idf-is-important-for-customer-innovation/ | OK HTTP 200 |
| 175 | https://www.infor.com/about | OK HTTP 200 |
| 182 | https://www.infor.com/news/infor-celebrates-20-years-industry-first-industry-always | OK HTTP 200 |
| 183 | https://www.infor.com/about | OK HTTP 200 |
| 183 | https://www.infor.cn/about | OK HTTP 200 |
| 184 | https://www.infor.com/news/koch-industries-completes-infor-acquisition | OK HTTP 200 |
| 184 | https://www.sec.gov/Archives/edgar/data/1556148/000119312520099046/d904977dex991.htm | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 185 | https://www.sec.gov/Archives/edgar/data/1556148/000119312512423442/d423454d10q.htm | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 186 | https://www.sec.gov/Archives/edgar/data/1344632/000115752310000080/a6135274ex99_1.htm | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 187 | https://www.sec.gov/Archives/edgar/data/938481/000119312506001715/dex994.htm | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 188 | https://hexagon.com/about/news-media/press-releases/1931040/hexagon-to-acquire-infors-eam-business-and-form-a-broader-strategic-relationship-with-infor-and-koch | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 188 | https://hexagon.com/about/news-media/press-releases/1951921/hexagon-completes-the-acquisition-of-infors-eam-business-and-has-resolved-on-an-issue-in-kind | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 189 | https://visualk.com/maintenance/infor-agrees-to-sell-its-eam-business-to-hexagon-ab-and-form-strategic-relationship/ | OK HTTP 200 |
| 190 | https://www.infor.com/mea/news/infor-acquires-lighthouse-systems | OK HTTP 200 |
| 191 | https://www.infor.com/news/press-release-infor-acquires-acumen-and-albanero | OK HTTP 200 |
| 192 | https://www.infor.com/solutions/erp/ln | OK HTTP 200 |
| 192 | https://www.infor.com/solutions/erp/m3 | OK HTTP 200 |
| 193 | https://ised-isde.canada.ca/cipo/trademark-search/1055918?lang=eng&langUrl=%3Flang%3Dfre | OK HTTP 200 |
| 196 | https://en.wikipedia.org/wiki/Infor | TIMEOUT 连接或读取超时 |
| 197 | https://en.wikipedia.org/wiki/Infor_XA | TIMEOUT 连接或读取超时 |
| 197 | https://en.wikipedia.org/wiki/Baan_Corporation | TIMEOUT 连接或读取超时 |
| 198 | https://www.itjungle.com/2022/05/25/why-infors-idf-is-important-for-customer-innovation/ | OK HTTP 200 |
| 199 | https://www.lillyworks.com/blog/from-ibm-to-lillyworks-an-evolution/ | OK HTTP 200 |
| 200 | https://www.erpadvisorsgroup.com/blog/infor-sx.e-roadmap-to-cloudsuite-distribution | OK HTTP 200 |
| 201 | https://www.ewweb.com/business-management/e-biz/article/20919634/software-shake-up | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 204 | https://wiki.mbalib.com/wiki/Infor%E5%85%AC%E5%8F%B8 | OK HTTP 200 |
| 205 | http://www.digital-times.com.cn/13936.html | OK HTTP 200 |

### `docs/resources/infor-login-guide.md`（1/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 14 | https://mingle-portal.inforcloudsuite.com/<租户ID>/<...> | OK HTTP 200 |

### `docs/resources/ion-integration.md`（22/26 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 45 | https://docs.infor.com/ | OK HTTP 200 |
| 46 | https://community.infor.com/kb/articles/20-infor-ion | OK HTTP 200 |
| 47 | https://training.fullonbaan.com/preview/preview_BOD.pdf | OK HTTP 200 |
| 48 | https://developer.infor.com/tutorials | OK HTTP 200 |
| 49 | https://docs.infor.com/zh-cn/ | OK HTTP 200 |
| 57 | https://samaintegrations.com/what-are-infor-bods-and-how-do-they-power-integration-in-ion/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 58 | https://samaconsultinginc.com/blogs/infor-ion-integration-guide-streamlining-enterprise-systems-for-2025/ | OK HTTP 200 |
| 59 | https://www.netray.co/resources/infor-ion-bod-message-processing | OK HTTP 200 |
| 60 | https://training.fullonbaan.com/ | OK HTTP 200 |
| 61 | https://www.crossroadsrmc.com/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 69 | https://marketplace.infor.com/ | OK HTTP 200 |
| 70 | https://docs.infor.com/ | OK HTTP 200 |
| 71 | https://training.fullonbaan.com/ | OK HTTP 200 |
| 72 | https://www.netray.co/resources/infor-ion-bod-message-processing | OK HTTP 200 |
| 112 | https://www.oasis-open.org/ | OK HTTP 200 |
| 113 | https://training.fullonbaan.com/preview/preview_BOD.pdf | OK HTTP 200 |
| 114 | https://docs.infor.com/ | OK HTTP 200 |
| 122 | https://community.infor.com/ | OK HTTP 200 |
| 123 | https://community.infor.com/ | OK HTTP 200 |
| 124 | https://training.fullonbaan.com/ | OK HTTP 200 |
| 125 | https://stackoverflow.com/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 133 | https://docs.infor.com/ | OK HTTP 200 |
| 134 | https://samaintegrations.com/what-are-infor-bods-and-how-do-they-power-integration-in-ion/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 136 | https://training.fullonbaan.com/preview/preview_BOD.pdf | OK HTTP 200 |
| 141 | https://www.netray.co/resources/infor-ion-bod-message-processing | OK HTTP 200 |
| 143 | https://community.infor.com/ | OK HTTP 200 |

### `docs/resources/jobs.md`（8/12 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 18 | https://www.infor.cn/about/careers | OK HTTP 200 |
| 19 | https://careers.infor.com/zh_CN/ | DEAD HTTP 404 |
| 20 | https://infor.avature.net/zh_CN/consultingservicesjobs | NETWORK 网络/代理连接失败 |
| 21 | https://www.linkedin.com/company/infor/jobs/ | ERROR HTTP 451 |
| 31 | https://erpcommunity.com/groups/infor/jobs | OK HTTP 200 |
| 32 | https://community.infor.com/ | OK HTTP 200 |
| 33 | https://www.linkedin.com/ | OK HTTP 200 |
| 111 | https://erpcommunity.com/groups/infor/jobs | OK HTTP 200 |
| 112 | https://partners.infor.com/ | OK HTTP 200 |
| 113 | https://www.linkedin.com/ | OK HTTP 200 |
| 114 | https://clutch.co/it-services/erp/infor | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 122 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/issues | OK HTTP 200 |

### `docs/resources/ln-4gl-tips.md`（7/7 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 509 | https://docs.infor.com/ | OK HTTP 200 |
| 510 | https://eduportal.infor.com/ | OK HTTP 200 |
| 511 | https://docs.infor.com/ | OK HTTP 200 |
| 518 | https://fullonbaan.com/ | OK HTTP 200 |
| 519 | https://blog.csdn.net/ | OK HTTP 200 |
| 520 | https://wx.zsxq.com/group/158585844512 | OK HTTP 200 |
| 569 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/issues/new | OK HTTP 200 |

### `docs/resources/ln-ai-agents-mcp.md`（25/29 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 20 | https://erp.today/infor-builds-ai-agents-into-automotive-distribution-and-cpq-software/ | OK HTTP 200 |
| 20 | https://www.infor.com/en-au/blog/cloudsuite-automotive-2026-10-automation-agentic-enterprise/ | OK HTTP 200 |
| 20 | https://www.zodioo.com/zh_TW/blog/industry-news-6/erx-agentic-erp-gartner-infor-1108-965 | OK HTTP 200 |
| 75 | https://www.infor.com/en-au/blog/infor-agentic-orchestrator-ai-value-drivers | OK HTTP 200 |
| 169 | https://perform.digital/blogs/agent2agent-internet-of-agents | OK HTTP 200 |
| 169 | https://inferenceloops.com/en/blog/a2a-and-the-agent-internet | TIMEOUT 连接或读取超时 |
| 209 | https://www.infor.com/en-au/blog/cloudsuite-automotive-2026-10-automation-agentic-enterprise | OK HTTP 200 |
| 209 | https://erp.today/infor-builds-ai-agents-into-automotive-distribution-and-cpq-software/ | OK HTTP 200 |
| 241 | https://pexon.com/connectors/infor | TIMEOUT 连接或读取超时 |
| 266 | https://workai.tv/?p=10060 | OK HTTP 200 |
| 301 | https://www.zodioo.com/zh_TW/blog/3/erp-agent-impact-infor-anthropic-1113-995 | OK HTTP 200 |
| 341 | https://erp.today/infor-builds-ai-agents-into-automotive-distribution-and-cpq-software/ | OK HTTP 200 |
| 341 | https://erpnews.com/infor-details-ai-agents-for-distribution-erp-warehouse-picking-and-finance/ | OK HTTP 200 |
| 341 | https://community.infor.com/releases/october2026/distribution | OK HTTP 200 |
| 365 | https://erp.today/infor-builds-ai-agents-into-automotive-distribution-and-cpq-software/ | OK HTTP 200 |
| 366 | https://www.infor.com/en-au/blog/cloudsuite-automotive-2026-10-automation-agentic-enterprise | OK HTTP 200 |
| 367 | https://www.infor.com/en-nl/blog/infor-cloudsuites-distribution-ai-october-2026 | OK HTTP 200 |
| 368 | https://www.infor.com/en-au/blog/infor-cpq-2026-10-release-embedded-ai | OK HTTP 200 |
| 369 | https://www.infor.com/en-au/blog/infor-agentic-orchestrator-ai-value-drivers | OK HTTP 200 |
| 370 | https://www.infor.com/platform/velocity-suite | OK HTTP 200 |
| 371 | https://www.zodioo.com/zh_TW/blog/industry-news-6/erx-agentic-erp-gartner-infor-1108-965 | OK HTTP 200 |
| 372 | https://workai.tv/?p=10060 | OK HTTP 200 |
| 373 | https://pexon.com/connectors/infor | TIMEOUT 连接或读取超时 |
| 374 | https://www.infor.com/en-au/news/infor-and-anthropic-announce-partnership | OK HTTP 200 |
| 375 | https://www.infor.com/en-au/blog/claude-in-manufacturing-operations | DEAD HTTP 404 |
| 376 | https://www.infor.com/platform/enterprise-ai/claude-connector | OK HTTP 200 |
| 377 | https://www.zodioo.com/zh_TW/blog/3/erp-agent-impact-infor-anthropic-1113-995 | OK HTTP 200 |
| 378 | https://community.infor.com/releases/october2026/distribution | OK HTTP 200 |
| 379 | https://perform.digital/blogs/agent2agent-internet-of-agents | OK HTTP 200 |

### `docs/resources/ln-dal-guide.md`（1/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 738 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/issues/new | OK HTTP 200 |

### `docs/resources/ln-dev-cookbook.md`（1/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 563 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/issues/new | OK HTTP 200 |

### `docs/resources/ln-extension-guide.md`（1/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 609 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/issues/new | OK HTTP 200 |

### `docs/resources/ln-performance.md`（1/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 505 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/issues/new | OK HTTP 200 |

### `docs/resources/ln-pi-reference.md`（1/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 687 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/issues/new | OK HTTP 200 |

### `docs/resources/ln-sessions.md`（1/6 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 11 | https://docs.infor.com/ln/10.5/zh-cn/lnolh/default.html | OK HTTP 200 |
| 54 | https://docs.infor.com/ln/10.6/zh-cn/lnolh/help/{pkg}/{mod}/{code}.html | DEAD HTTP 404 |
| 55 | https://docs.infor.com/ln/10.7/zh-cn/lnolh/help/{pkg}/{mod}/{code}.html | DEAD HTTP 404 |
| 56 | https://docs.infor.com/ln/10.8/zh-cn/lnolh/{pkg}olh/help/{pkg}/{mod}/{code}.html | DEAD HTTP 404 |
| 57 | https://docs.infor.com/ln/2024.x/zh-cn/lnolh/{pkg}olh/help/{pkg}/{mod}/{code}.html | DEAD HTTP 404 |
| 58 | https://docs.infor.com/ln/2025.x/en-us/lnolh/{pkg}olh/help/{pkg}/{mod}/{code}.html | DEAD HTTP 404 |

### `docs/resources/long-tail-keywords.md`（1/2 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 55 | https://www.google.com/search?q='+encodeURIComponent(r[0])+ | SSL 证书/SSL 异常 |
| 56 | https://www.bing.com/search?q='+encodeURIComponent(r[0])+ | OK HTTP 200 |

### `docs/resources/news.md`（52/71 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 29 | https://erpnews.com/infor-details-ai-agents-for-distribution-erp-warehouse-picking-and-finance/ | OK HTTP 200 |
| 65 | https://community.infor.com/ | OK HTTP 200 |
| 81 | https://www.infor.com/news/infor-named-leader-2026-gartner-magic-quadrant-warehouse-management-systems | OK HTTP 200 |
| 82 | https://www.infor.com/news/infor-leader-6th-consecutive-year-2026-gartner-mq-cloud-erp-product-centric | OK HTTP 200 |
| 83 | https://www.infor.com/ | ERROR TooManyRedirects: Exceeded 30 redirects. |
| 86 | https://www.infor.com/news/infor-named-leader-2026-gartner-wfm-technology | OK HTTP 200 |
| 101 | https://www.infor.com/news/infor-leader-6th-consecutive-year-2026-gartner-mq-cloud-erp-product-centric | OK HTTP 200 |
| 107 | https://www.infor.com/en-gb/resources/gartner-names-cloudsuite-solutions-as-leader | OK HTTP 200 |
| 107 | https://itbrief.com.au/story/erx-the-next-generation-of-enterprise-software | OK HTTP 200 |
| 107 | https://erp.today/infor-erx-agentic-enterprise-erp/ | OK HTTP 200 |
| 117 | https://www.infor.com/en-au/blog/cloudsuite-automotive-2026-10-automation-agentic-enterprise | OK HTTP 200 |
| 118 | https://www.infor.com/en-nl/blog/infor-cloudsuites-distribution-ai-october-2026 | OK HTTP 200 |
| 119 | https://www.infor.com/en-au/blog/infor-cpq-2026-10-release-embedded-ai | OK HTTP 200 |
| 123 | https://erp.today/infor-builds-ai-agents-into-automotive-distribution-and-cpq-software/ | OK HTTP 200 |
| 123 | https://erpnews.com/infor-details-ai-agents-for-distribution-erp-warehouse-picking-and-finance/ | OK HTTP 200 |
| 123 | https://www.zodioo.com/blog/3/erp-ai-shipping-status-due-diligence-1108-964 | OK HTTP 200 |
| 130 | https://itbrief.com.au/story/vanuatu-signs-aud-10-47-million-deal-to-modernise-finance | OK HTTP 200 |
| 130 | https://enterpriseitworld.com/vanuatu-awards-au10-47-million-infor-contract-to-modernise-government-financial-systems/ | OK HTTP 200 |
| 136 | https://www.infor.com/news/infor-unveils-its-expanded-infor-industry-ai | OK HTTP 200 |
| 154 | https://www.infor.com/en-au/news/infor-and-anthropic-announce-partnership | OK HTTP 200 |
| 154 | https://www.infor.com/en-au/blog/claude-in-manufacturing-operations | DEAD HTTP 404 |
| 154 | https://www.infor.com/platform/enterprise-ai/claude-connector | OK HTTP 200 |
| 154 | https://www.erpimplementation.eu/en/erp-weekly-watch-17-21-november-2026-acquisition-sovereign-cloud-ai-agents | TIMEOUT 连接或读取超时 |
| 167 | https://www.infor.com/apac/news/infor-appoints-geoff-thomas-to-lead-asia-pacific-japan | OK HTTP 200 |
| 168 | https://eiconsulting.cn/newsinfo/8981661.html | OK HTTP 200 |
| 169 | https://eiconsulting.cn/newsinfo/8999321.html | OK HTTP 200 |
| 170 | https://eiconsulting.cn/newsinfo/9015969.html | OK HTTP 200 |
| 171 | https://www.runsyschina.com/case-item-82.html | DEAD HTTP 404 |
| 172 | https://eiconsulting.cn/newsinfo/11256035.html | OK HTTP 200 |
| 173 | https://www.zgswcn.com/news.html?aid=358809 | OK HTTP 200 |
| 173 | https://finance.sina.com.cn/roll/2026-07-26/doc-inikcucw8620694.shtml | OK HTTP 200 |
| 173 | https://www.cgcc.org.cn/shdt/1/54620.html | OK HTTP 200 |
| 174 | https://www.qcc.com/creport/a69bf7f350938c2eb984d3fadd402bfb.html | OK HTTP 200 |
| 216 | https://www.infor.com/apac/news/infor-appoints-geoff-thomas-to-lead-asia-pacific-japan | OK HTTP 200 |
| 216 | https://www.crnasia.com/news/2026/channel-news/infor-unveils-new-leadership-appointments-for-apac | OK HTTP 200 |
| 218 | https://www.qcc.com/creport/a69bf7f350938c2eb984d3fadd402bfb.html | OK HTTP 200 |
| 220 | https://www.21cloudbox.com/support/infor-cloudsuite-china.html | OK HTTP 200 |
| 228 | http://www.xiaoshanjob.com/job3179139001.shtml | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 229 | http://job.jdzj.com/job3967073.shtml | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 230 | https://m.liepin.com/job/1983871229.shtml | OK HTTP 200 |
| 231 | https://www.jdzj.com/news/234546.html | OK HTTP 200 |
| 247 | http://mp.weixin.qq.com/s?__biz=MzIzMTc2MDQyOQ==&mid=2247492789&idx=1&sn=5405fd2c4d1aecf12ce6205a8a19beb5&chksm=e9e46f58fb8a07dc6383f21569131e3e5c9853a5a40776012af421eabdadf99aae97042e2e0a#rd | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 248 | http://www.gree-wire.com/zh-cn/about | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 249 | https://bebee.com/br/jobs/especialista-em-erp-infor-ln-gree-electric-appliances-do-brasil-manaus-amazonas--theirstack-731519690 | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 249 | https://bebee.com/br/jobs/especialista-em-erp-gree-electric-appliances-do-brasil-manaus-amazonas--theirstack-724757899 | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 250 | http://mp.weixin.qq.com/s?__biz=MzA4NTg5NDYxOA==&mid=2247484660&idx=1&sn=ed28c99197b1c57e890db3860dfcd8a7&chksm=9e3bdffaab193d8b5e345bc05d5ba8ac2e0acc5ffafe93a65f0c9a1994347b93b8393a13be9b#rd | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 265 | https://www.yunshuzhaobiao.com/news-dcfed52b767f512f1e8e0ac00cef4da2 | OK HTTP 200 |
| 265 | https://liaoning.zhaobiao.cn/succeed_v_b7ae9905dac2ceef4a6b6be98a59987a.html | ERROR HTTP 521 |
| 265 | https://aiqicha.baidu.com/tenderbidding/detail?dataId=6e85afd80f75f723976cfac6284d467870b67adf&pid=31881723026310 | OK HTTP 200 |
| 266 | https://www.yunshuzhaobiao.com/news-3c0c4ccedfda64e129b69882d8b49b35 | OK HTTP 200 |
| 267 | https://zcwzc.com/bid-info/220607 | NETWORK 网络/代理连接失败 |
| 299 | https://www.seedops.co/activities/relyans-max/max-successfully-completed-an-end-to-end-business-process-simulation-of-its-new-infor-ln-erp-system-after-months-of-development-preparation-and-training-4864005 | OK HTTP 200 |
| 312 | https://jobradar.live/ilan/ac3c1b5a-6601-49d9-8473-70dc08784517 | TIMEOUT 连接或读取超时 |
| 324 | https://progressive-tsl.com/press-release-sparrows-group-engages-progressive/ | OK HTTP 200 |
| 325 | https://www.businessinsider.tw/article/10818 | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 325 | https://www.infor.com/apac/customer-stories/eagle-foods-forecasting | OK HTTP 200 |
| 326 | https://www.infor.com/customer-stories/oglaend-system-faster-standardized-operations | OK HTTP 200 |
| 326 | https://www.infor.com/nordics/blog/oglaend-system-intelligent-operations-infor-velocity-suite | OK HTTP 200 |
| 327 | https://erp.today/infor-and-wholesail-bring-peer-payment-data-to-distribution-credit-teams | OK HTTP 200 |
| 327 | https://www.businesswire.com/news/home/20261117571599/en/Infor-and-Wholesail-Bring-Real-Time-Credit-Intelligence-to-HVAC-Electrical-and-Building-Materials-Distributors | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 328 | https://finance.yahoo.com/technology/ai/articles/suppli-brings-autonomous-ar-execution-130900627.html | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 328 | https://pro.edgex.exchange/zh-MY/news/article/suppli-autonomous-ar-infor-csd | OK HTTP 200 |
| 329 | https://www.nagarro.com/en/news-press-release/nagarro-and-infor-partner-to-drive-industry-curated-erp-transformation-across-north-america | OK HTTP 200 |
| 330 | https://alion.io/company/infor/news | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 330 | https://www.infor.com/customer-stories/thai-fine-sinter-accelerates-financial-reporting | OK HTTP 200 |
| 332 | https://www.seedops.co/activities/infor/velocity-suite-is-used-by-gl-nd-system-group-to-bring-together-process-mining-automation-and-ai-agents-to-create-a-more-standardized-way-of-working-across-its-operations-8779352 | DEAD HTTP 404 |
| 368 | https://mp.weixin.qq.com/s?__biz=MzcwNjAwNDE0Nw==&mid=2247483826&idx=1&sn=8510bdd9df37c85950b443c61215b05a&chksm=f56ae97005576776ec86fecef9f31c8ba023b22a1085f856d0f2e8e9c73e493a914b2ae67389#rd | OK HTTP 200 |
| 369 | https://www.zodioo.com/zh_TW/blog/3/erp-agent-impact-infor-anthropic-1113-995 | OK HTTP 200 |
| 406 | https://www.infor.com/news | OK HTTP 200 |
| 407 | https://community.infor.com/releases/october2026/distribution | OK HTTP 200 |
| 408 | https://community.infor.com/ | OK HTTP 200 |

### `docs/resources/official-docs.md`（26/29 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 10 | https://docs.infor.com/ | OK HTTP 200 |
| 20 | https://docs.infor.com/ln/10.7/zh-cn/lnolh/default.html | OK HTTP 200 |
| 21 | https://docs.infor.com/m3/ | OK HTTP 200 |
| 22 | https://docs.infor.com/csi/ | OK HTTP 200 |
| 23 | https://docs.infor.com/fsm/ | OK HTTP 200 |
| 24 | https://docs.infor.com/sun/ | OK HTTP 200 |
| 25 | https://docs.infor.com/epm/ | OK HTTP 200 |
| 33 | https://docs.infor.com/wms/ | OK HTTP 200 |
| 34 | https://docs.infor.com/nexus/ | OK HTTP 200 |
| 35 | https://docs.infor.com/tms/ | OK HTTP 200 |
| 43 | https://docs.infor.com/hcm/ | OK HTTP 200 |
| 51 | https://www.hexagon.com/asset-management-industries | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 59 | https://docs.infor.com/factorytrack/ | OK HTTP 200 |
| 67 | https://docs.infor.com/crm/ | OK HTTP 200 |
| 68 | https://docs.infor.com/cpq/ | OK HTTP 200 |
| 76 | https://docs.infor.com/infor-os/ | OK HTTP 200 |
| 77 | https://docs.infor.com/ion/ | OK HTTP 200 |
| 78 | https://docs.infor.com/ion-api/ | OK HTTP 200 |
| 79 | https://docs.infor.com/mingle/ | OK HTTP 200 |
| 80 | https://docs.infor.com/birst/ | OK HTTP 200 |
| 81 | https://docs.infor.com/ai/ | OK HTTP 200 |
| 89 | https://docs.infor.com/ion/ | OK HTTP 200 |
| 90 | https://docs.infor.com/infor-os/ | OK HTTP 200 |
| 91 | https://marketplace.infor.com/ | OK HTTP 200 |
| 92 | https://developers.infor.com/ | NETWORK 网络/代理连接失败 |
| 100 | https://docs.infor.com/ln/10.7/zh-cn/lnolh/default.html | OK HTTP 200 |
| 101 | https://www.infor.cn/ | ERROR TooManyRedirects: Exceeded 30 redirects. |
| 102 | https://docs.infor.com/zh-cn/ | OK HTTP 200 |
| 128 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/issues/new | OK HTTP 200 |

### `docs/resources/release-notes.md`（39/41 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 21 | https://www.infor.com/products/enhancements | OK HTTP 200 |
| 22 | https://www.infor.com/blog/infor-cloudsuite-distribution-april-2026-release | OK HTTP 200 |
| 34 | https://inforlogic.com/blog/infor-syteline-april-2026-release/ | OK HTTP 200 |
| 35 | https://www.suretysystems.com/insights/infor-cloudsuite-service-industries-guide-to-latest-release/ | OK HTTP 200 |
| 47 | https://docs.infor.com/ | OK HTTP 200 |
| 66 | https://www.infor.com/blog/infor-industry-ai-2026-10-release | OK HTTP 200 |
| 97 | https://www.infor.com/en-au/blog/cloudsuite-automotive-2026-10-automation-agentic-enterprise | OK HTTP 200 |
| 98 | https://www.infor.com/en-nl/blog/infor-cloudsuites-distribution-ai-october-2026 | OK HTTP 200 |
| 99 | https://www.infor.com/en-au/blog/infor-cpq-2026-10-release-embedded-ai | OK HTTP 200 |
| 103 | https://erp.today/infor-builds-ai-agents-into-automotive-distribution-and-cpq-software/ | OK HTTP 200 |
| 103 | https://erpnews.com/infor-details-ai-agents-for-distribution-erp-warehouse-picking-and-finance/ | OK HTTP 200 |
| 103 | https://community.infor.com/releases/october2026/distribution | OK HTTP 200 |
| 117 | https://www.infor.com/en-au/news/infor-and-anthropic-announce-partnership | OK HTTP 200 |
| 117 | https://www.infor.com/en-au/blog/claude-in-manufacturing-operations | DEAD HTTP 404 |
| 117 | https://www.infor.com/platform/enterprise-ai/claude-connector | OK HTTP 200 |
| 125 | https://www.eclgrp.com/blog/infor-sunsystems-cloud-october-2025-release-highlights | OK HTTP 200 |
| 126 | https://www.infor.com/en-sg/resources/infor-sunsystems-cloud-redefines-finance | OK HTTP 200 |
| 136 | https://docs.infor.com/colemanai/2025.x/en-us/colemanaiug/default.html | OK HTTP 200 |
| 137 | https://www.linkedin.com/pulse/integration-infor-erp-coleman-ai-microsoft-copilot-50-ramasamy-phd--lg2vc | ERROR HTTP 451 |
| 143 | https://infoteam.no/wp-content/uploads/2025/03/05-250318-Strategy-and-Roadmap-M3-CloudSuites.pdf | OK HTTP 200 |
| 153 | https://docs.infor.com/ | OK HTTP 200 |
| 154 | https://infoteam.no/wp-content/uploads/2025/03/05-250318-Strategy-and-Roadmap-M3-CloudSuites.pdf | OK HTTP 200 |
| 155 | https://docs.infor.com/ | OK HTTP 200 |
| 156 | https://docs.infor.com/ | OK HTTP 200 |
| 157 | https://www.eclgrp.com/blog/infor-sunsystems-cloud-october-2025-release-highlights | OK HTTP 200 |
| 158 | https://docs.infor.com/ai/ | OK HTTP 200 |
| 159 | https://community.infor.com/kb/articles/20-infor-ion | OK HTTP 200 |
| 160 | https://docs.infor.com/ | OK HTTP 200 |
| 161 | https://docs.infor.com/ | OK HTTP 200 |
| 162 | https://docs.infor.com/ | OK HTTP 200 |
| 163 | https://www.databricks.com/blog/infor-nexus-databricks-data-intelligent-future-supply-chains | OK HTTP 200 |
| 164 | https://samaconsultinginc.com/blogs/maximizing-sales-efficiency-with-infor-cpq-a-step-by-step-guide/ | OK HTTP 200 |
| 172 | https://docs.infor.com/zh-cn/ | OK HTTP 200 |
| 173 | https://community.infor.com/ | OK HTTP 200 |
| 174 | https://sunsystems.co.uk/blog/ | OK HTTP 200 |
| 175 | https://blog.trginternational.com/ | OK HTTP 200 |
| 176 | https://infoteam.no/wp-content/uploads/2025/03/05-250318-Strategy-and-Roadmap-M3-CloudSuites.pdf | OK HTTP 200 |
| 184 | https://community.infor.com/ | OK HTTP 200 |
| 185 | https://www.infor.com/contact | OK HTTP 200 |
| 186 | https://blog.trginternational.com/ | OK HTTP 200 |
| 194 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/issues | OK HTTP 200 |

### `docs/resources/tools.md`（76/87 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 18 | https://github.com/infor-cloud | OK HTTP 200 |
| 19 | https://github.com/infor-cloud/m3-h5-sdk | OK HTTP 200 |
| 20 | https://github.com/infor-cloud/xtendm3 | OK HTTP 200 |
| 21 | https://github.com/infor-cloud/ion-api-sdk | OK HTTP 200 |
| 22 | https://github.com/infor-cloud | OK HTTP 200 |
| 28 | https://github.com/shubham225/infor-ln-devtools | OK HTTP 200 |
| 29 | https://docs.infor.com/ln/10.4/en-us/lnolh/docs/ln_10.4_devtoolsdg__en-us.pdf | OK HTTP 200 |
| 30 | https://docs.infor.com/ln/10.4/en-us/lnolh/docs/ln_10.4_devtoolsdg__en-us.pdf | OK HTTP 200 |
| 31 | https://docs.infor.com/ln/2024.x/zh-cn/lnolh/default.html | OK HTTP 200 |
| 37 | https://docs.infor.com/ionapi/2021-x/en-us/ionapiag_cloud/default.html | OK HTTP 200 |
| 38 | https://www.netray.co/resources/infor-ion-bod-message-processing | OK HTTP 200 |
| 39 | https://support.infor.com/esknowbase/root/DLPublic/47748/ion_12.0.x_ionopdg_en-us.pdf | OK HTTP 200 |
| 40 | https://docs.infor.com/lsf/10.0/en-us/lsfibmiolh/ilpxpcg/npv1491492732984.html | OK HTTP 200 |
| 41 | https://www.infor.cn/resources/infor-mingle | OK HTTP 200 |
| 51 | https://www.infor.com/platform/data-insights/birst-analytics | OK HTTP 200 |
| 52 | https://www.infor.com/resources/infor-coleman-ai-platform | OK HTTP 200 |
| 53 | https://docs.infor.com/colemanai/2025.x/en-us/colemanaiug/default.html | OK HTTP 200 |
| 59 | https://www.infor.com/platform/application-development/robotic-process-automation | OK HTTP 200 |
| 60 | https://developer.infor.com/tutorials/robotic-process-automation | OK HTTP 200 |
| 61 | https://www.infor.cn/platform/ipaas | OK HTTP 200 |
| 67 | https://www.infor.com/resources/infor-document-management | OK HTTP 200 |
| 68 | https://docs.infor.com/inforosltr/2023.x/en-us/useradminlib_onpremises/idmug/default.html | OK HTTP 200 |
| 69 | https://www.mynewsdesk.com/accure/news/accure-adds-ai-powered-automation-and-conversion-factory-2-dot-0-to-accure-cloudsuite-for-infor-m3-cutting-legacy-migration-time-from-months-to-days-507573 | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 75 | https://docs.infor.com/ln/10.7/zh-cn/lnolh/help/docs/es_reporting.html | OK HTTP 200 |
| 76 | https://docs.infor.com/ln/10.7/zh-cn/lnolh/help/docs/es_reporting.html | OK HTTP 200 |
| 77 | https://infor-cloudsuite-business-intelligence-videos-infor-bi-erp.hubs.vidyard.com/watch/kPQvMgD2yAAJGAjnRqbdxD | OK HTTP 200 |
| 87 | https://www.infor.cn/solutions/erp/ln | OK HTTP 200 |
| 88 | https://xibis.nl/wp-content/uploads/2025/07/1262_Xibis_Infor-PLM-for-Discrete_ENG.pdf | DEAD HTTP 404 |
| 89 | https://www.infor.cn/solutions/scm/plm/fashion | OK HTTP 200 |
| 95 | https://www.infor.com/solutions/scm | OK HTTP 200 |
| 96 | https://www.infor.com/solutions/scm/warehouse-management-system | OK HTTP 200 |
| 97 | https://www.infor.com/solutions/scm/planning | OK HTTP 200 |
| 103 | https://www.infor.com/products/ | OK HTTP 200 |
| 104 | https://hexagon.com/solutions/enterprise-asset-management | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 110 | https://www.infor.com/solutions/erp/financials | OK HTTP 200 |
| 111 | https://www.infor.com/solutions/erp/sunsystems | OK HTTP 200 |
| 112 | https://www.infor.com/products/customer-experience-suite/crm | OK HTTP 200 |
| 113 | https://www.erpresearch.com/en-us/infor-cloudsuite-quality-management-qms | TIMEOUT 连接或读取超时 |
| 119 | https://www.erpresearch.com/en-us/infor-cloudsuite-for-healthcare | TIMEOUT 连接或读取超时 |
| 120 | https://www.infor.cn/products/cloudsuite-public-sector | OK HTTP 200 |
| 121 | https://hcm-childrens-prd.inforcloudsuite.com/hcm/xmlhttp/landmark/ISDInstall.html | OK HTTP 200 |
| 129 | https://market.infor.com/en-US/apps/413844/m3-data-mover/support | OK HTTP 200 |
| 130 | https://fortude.co/blog/move-data-to-infors-multi-tenant-cloud-faster-and-reliably-with-m3-data-import-tool-for-multi-tenant-mdi-mt/ | OK HTTP 200 |
| 131 | https://blog.csdn.net/2401_85211680/article/details/139267958 | ERROR HTTP 521 |
| 132 | https://community.infor.com/discussion/20990/is-there-a-way-to-use-the-ion-tools-to-take-the-place-for-an-edi-tool | OK HTTP 200 |
| 140 | https://marketplace.infor.com/en-US/apps/389934/cicd-utility-for-github | OK HTTP 200 |
| 141 | https://market.infor.com/en-US/apps/413844/m3-data-mover/support | OK HTTP 200 |
| 142 | https://market.infor.com/en-US/listing?cat=116285&page=1&locale=en-US | OK HTTP 200 |
| 144 | https://marketplace.infor.com/ | OK HTTP 200 |
| 154 | https://playbook.fullonbaan.com/ | OK HTTP 200 |
| 155 | https://www.netray.co/resources/infor-m3-api-toolkit-development | OK HTTP 200 |
| 156 | https://fortude.co/blog/how-to-build-web-applications-for-infor-m3-web-sdk-and-odin-framework/ | OK HTTP 200 |
| 157 | https://docbits.com/en/infor-rpa/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 158 | https://workik.com/infor-erp-code-generator | OK HTTP 200 |
| 159 | https://www.crossroadsrmc.com/Software/Infor-LN-Baan/Customization-Without-Source-Code | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 165 | https://www.dckap.com/blog/infor-integration/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 166 | https://integrationwizards.com/infor_ion.html | OK HTTP 200 |
| 167 | https://www.clearskyerp.com/solutions/infor-platform-technology | OK HTTP 200 |
| 173 | https://www.visualsouth.com/blog/infor-integrations | OK HTTP 200 |
| 174 | https://www.crossroadsrmc.com/Resources/Infor-ERP-Tips-News/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 175 | https://www.xencoreglobal.com/data-migration/ | OK HTTP 200 |
| 176 | https://migration-labs.com/data-migration.html | OK HTTP 200 |
| 184 | https://aws.amazon.com/marketplace/featured-seller/infor | OK HTTP 200 |
| 185 | https://www.koenig-solutions.com/infor-m3-training-course | OK HTTP 200 |
| 193 | https://developer.infor.com/ | OK HTTP 200 |
| 194 | https://docs.infor.com/ | OK HTTP 200 |
| 195 | https://infor-cloud.github.io/xtendm3/docs/documentation | OK HTTP 200 |
| 196 | https://playbook.fullonbaan.com/ | OK HTTP 200 |
| 197 | https://www.netray.co/resources/infor-ln-session-creation-modification | OK HTTP 200 |
| 207 | https://cfretty.github.io/assets/files/lmrk_2023.x_lmrkwsrg__en-us.pdf | OK HTTP 200 |
| 208 | https://docs.infor.com/lmrk/2025.x/en-us/lmrkolh/default.html | OK HTTP 200 |
| 209 | https://hcm-childrens-prd.inforcloudsuite.com/hcm/xmlhttp/landmark/ISDInstall.html | OK HTTP 200 |
| 215 | https://community.infor.com/ | OK HTTP 200 |
| 216 | https://support.infor.com/ | OK HTTP 200 |
| 217 | http://www.lawsonguru.com/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 227 | https://www.workato.com/integrations/inforerp | OK HTTP 200 |
| 228 | https://www.makini.io/integrations/infor-erp-m3 | OK HTTP 200 |
| 229 | https://www.novacura.com/flow-for-infor/ | OK HTTP 200 |
| 230 | https://www.infoviewsystems.com/inforpa-connector-for-mulesoft/ | OK HTTP 200 |
| 231 | https://www.xencoreglobal.com/infor-erp-e-commerce-platforms/ | OK HTTP 200 |
| 237 | https://infor-cloud.github.io/xtendm3/docs/examples/Templates | OK HTTP 200 |
| 238 | https://github.com/infor-cloud/xtendm3-extension-examples | OK HTTP 200 |
| 239 | https://market.infor.com/en-US/apps/436252/fortest/features | OK HTTP 200 |
| 240 | https://fortude.co/blog/move-data-to-infors-multi-tenant-cloud-faster-and-reliably-with-m3-data-import-tool-for-multi-tenant-mdi-mt/ | OK HTTP 200 |
| 246 | https://github.com/newbaanboard/baanboard | OK HTTP 200 |
| 247 | https://repo.fullonbaan.com/ | OK HTTP 200 |
| 248 | https://github.com/cuiwenyuan/infor-bw-dotnet-baanlib | OK HTTP 200 |

### `docs/resources/training.md`（14/21 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 40 | https://www.infor.com/company/education | DEAD HTTP 404 |
| 41 | https://education.infor.com/ | OK HTTP 200 |
| 42 | https://www.infor.com/company/education/certifications | DEAD HTTP 404 |
| 68 | https://education.infor.com/ | OK HTTP 200 |
| 94 | https://partners.infor.com/ | OK HTTP 200 |
| 122 | https://www.youtube.com/c/Infor | TIMEOUT 连接或读取超时 |
| 148 | https://community.infor.com/events | OK HTTP 200 |
| 174 | https://www.linkedin.com/learning/search?keywords=infor | OK HTTP 200 |
| 194 | https://www.udemy.com/courses/search/?q=erp | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 216 | https://docs.infor.com/ | OK HTTP 200 |
| 217 | https://developer.infor.com/ | OK HTTP 200 |
| 243 | https://developer.infor.com/ | OK HTTP 200 |
| 244 | https://developer.infor.com/api | OK HTTP 200 |
| 270 | https://docs.xtendm3.com/ | NETWORK 网络/代理连接失败 |
| 271 | https://github.com/infor | OK HTTP 200 |
| 297 | https://www.fullonbaan.com/ | OK HTTP 200 |
| 331 | https://www.infor.com/company/education/certifications | DEAD HTTP 404 |
| 358 | https://partners.infor.com/ | OK HTTP 200 |
| 382 | https://so.csdn.net/so/search?q=infor | OK HTTP 200 |
| 402 | https://www.zhihu.com/search?type=content&q=infor | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 424 | https://erproof.com/ | OK HTTP 200 |

### `docs/resources/videos.md`（21/30 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 18 | https://eduportal.infor.com/education/Tutorials | OK HTTP 200 |
| 19 | https://www.infor.com/customer-success/education | OK HTTP 200 |
| 25 | https://www.infor.cn/resources/erp-demo-video | OK HTTP 200 |
| 26 | https://www.infor.com/resources/a-demo-walkthrough-of-infor-wms | OK HTTP 200 |
| 27 | https://www.infor.com/resources/infor-m3-built-for-the-digital-age | OK HTTP 200 |
| 28 | https://www.infor.com/resources/infor-cloudsuite-hcm-demo | OK HTTP 200 |
| 29 | https://wm-synergy.com/infor-cloudsuite-industrial-syteline-on-demand-demo-gallery/ | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 30 | https://manufacturing-erp-videos-infor-ln-cloudsuite-manufacturing.hubs.vidyard.com/ | OK HTTP 200 |
| 40 | https://www.youtube.com/channel/UCYT7snIHzheVwSx4M7DFuVA | TIMEOUT 连接或读取超时 |
| 41 | https://training.fullonbaan.com/ | OK HTTP 200 |
| 42 | https://home.fullonbaan.com/ | OK HTTP 200 |
| 43 | https://www.youtube.com/@VisualSouth | TIMEOUT 连接或读取超时 |
| 44 | https://www.youtube.com/@CrossRoadsERP | TIMEOUT 连接或读取超时 |
| 45 | https://customerfx.com/ | NETWORK 网络/代理连接失败 |
| 52 | https://www.itqlick.com/infor-m3/demo | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 61 | https://zhuanlan.zhihu.com/p/357605915 | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 62 | https://cloud.tencent.com/developer/article/1889346 | OK HTTP 200 |
| 63 | https://zhuanlan.zhihu.com/p/503636078 | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 64 | https://www.bilibili.com/video/BV1QG41197EG/ | OK HTTP 200 |
| 74 | https://eduportal.infor.com/ | OK HTTP 200 |
| 75 | https://training.fullonbaan.com/ | OK HTTP 200 |
| 76 | https://home.fullonbaan.com/ | OK HTTP 200 |
| 77 | https://globalbaan.com/ | OK HTTP 200 |
| 78 | https://www.igmguru.com/erp-training/infor-ln-training | OK HTTP 200 |
| 79 | https://www.maxmunus.com/page/infor-cloudsuite-training | OK HTTP 200 |
| 80 | https://www.koenig-solutions.com/infor-m3-training-course | OK HTTP 200 |
| 88 | https://www.infor.com | ERROR TooManyRedirects: Exceeded 30 redirects. |
| 89 | https://www.visualsouth.com/ | OK HTTP 200 |
| 90 | https://samaconsultinginc.com/ | OK HTTP 200 |
| 109 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/issues/new | OK HTTP 200 |

### `docs/resources/wechat-communities.md`（8/8 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 44 | https://cloud.tencent.com/developer/user/1550982 | OK HTTP 200 |
| 67 | https://www.e-works.net.cn/ | OK HTTP 200 |
| 80 | https://www.xuanxingbao.com/ | OK HTTP 200 |
| 93 | https://www.36dianping.com/ | OK HTTP 200 |
| 106 | https://www.ruanfujia.com/ | OK HTTP 200 |
| 158 | https://wx.zsxq.com/group/158585844512 | OK HTTP 200 |
| 176 | https://www.douyin.com/search/旺财码农崔文远 | OK HTTP 200 |
| 213 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/issues/new | OK HTTP 200 |

### `docs/sponsorship.md`（1/1 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 119 | https://github.com/cuiwenyuan | OK HTTP 200 |

### `docs/submission-guide.md`（2/9 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 53 | https://... | ERROR InvalidURL: URL has an invalid label. |
| 69 | https://... | ERROR InvalidURL: URL has an invalid label. |
| 121 | https://... | ERROR InvalidURL: URL has an invalid label. |
| 122 | https://... | ERROR InvalidURL: URL has an invalid label. |
| 148 | https://... | ERROR InvalidURL: URL has an invalid label. |
| 149 | https://... | ERROR InvalidURL: URL has an invalid label. |
| 150 | https://... | ERROR InvalidURL: URL has an invalid label. |
| 166 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources/issues/new?template=feature-request.md | OK HTTP 200 |
| 182 | https://github.com/cuiwenyuan/infor-ecosystem-open-resources.git | OK HTTP 200 |

### `docs/troubleshooting/general-tips.md`（2/7 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 106 | https://your-tenant.infor.com/api/v1/health | NETWORK 网络/代理连接失败 |
| 113 | https://your-tenant.infor.com/InforIONAPI/oauth2/token | NETWORK 网络/代理连接失败 |
| 119 | https://your-tenant.infor.com/api/v1/items | NETWORK 网络/代理连接失败 |
| 122 | https://your-tenant.infor.com/api/v1/items | NETWORK 网络/代理连接失败 |
| 182 | https://community.infor.com/ | OK HTTP 200 |
| 183 | https://support.infor.com/ | OK HTTP 200 |
| 184 | https://stackoverflow.com/questions/tagged/baan | BLOCKED HTTP 403（反爬/权限，需人工确认） |

### `docs/troubleshooting/index.md`（6/6 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 77 | https://docs.infor.com/ln/10.5/en-us/lnolh/help/tt/errors/overview.html | OK HTTP 200 |
| 78 | https://support.infor.com/esknowbase/root/DLPublic/16/Error_Message_Guide_vol-2_0612.pdf | OK HTTP 200 |
| 79 | https://docs.infor.com/m3/core/latest/en-us/useradminlib_cloud/default.html | OK HTTP 200 |
| 80 | https://support.infor.com/esknowbase/root/DLPublic/47748/ion_12.0.x_ionopdg_en-us.pdf | OK HTTP 200 |
| 81 | https://docs.infor.com/ionapi/2021-x/en-us/ionapiag_cloud/default.html | OK HTTP 200 |
| 87 | https://community.infor.com/ | OK HTTP 200 |

### `docs/troubleshooting/ion-error-codes.md`（6/10 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 43 | https://schema.infor.com/ | OK HTTP 200 |
| 44 | https://www.netray.co/resources/infor-ion-bod-message-processing | OK HTTP 200 |
| 83 | https://community.infor.com/discussion/34897/infor-ion-error-bod-confirm-bod-resubmit-original-message/p1 | OK HTTP 200 |
| 84 | https://community.infor.com/discussion/399/is-it-possible-for-fail-a-bod-so-it-will-generate-error-bod | OK HTTP 200 |
| 104 | https://your-tenant.infor.com/InforIONAPI/oauth2/token | NETWORK 网络/代理连接失败 |
| 129 | https://docs.infor.com/ionapi/2021-x/en-us/ionapiag_cloud/default.html | OK HTTP 200 |
| 145 | https://schema.infor.com/ | OK HTTP 200 |
| 147 | https://your-tenant.infor.com/`） | NETWORK 网络/代理连接失败 |
| 188 | https://your-tenant.infor.com/InforIONAPI/bod | NETWORK 网络/代理连接失败 |
| 194 | https://your-tenant.infor.com/InforIONAPI/bod/status/{bod-id} | NETWORK 网络/代理连接失败 |

### `docs/troubleshooting/ln-error-codes.md`（3/4 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 62 | https://docs.infor.com/ln/10.5/en-us/lnolh/help/tt/errors/overview.html | OK HTTP 200 |
| 63 | https://stackoverflow.com/questions/tagged/baan | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 99 | https://docs.infor.com/ln/10.5/en-us/lnolh/help/tt/errors/overview.html | OK HTTP 200 |
| 184 | https://docs.infor.com/ | OK HTTP 200 |

### `docs/troubleshooting/m3-error-codes.md`（9/17 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 32 | https://infor-cloud.github.io/xtendm3/docs/documentation | OK HTTP 200 |
| 33 | https://community.infor.com/discussion/11750/coding-xtendm3-error-handling/p1 | OK HTTP 200 |
| 57 | https://community.infor.com/discussion/34897/infor-ion-error-bod-confirm-bod-resubmit-original-message/p1 | OK HTTP 200 |
| 58 | https://docs.infor.com/ionapi/2021-x/en-us/ionapiag_cloud/default.html | OK HTTP 200 |
| 59 | https://support.infor.com/esknowbase/root/DLPublic/47748/ion_12.0.x_ionopdg_en-us.pdf | OK HTTP 200 |
| 82 | https://docs.infor.com/wms/latest/en-us/ | DEAD HTTP 404 |
| 83 | https://stackoverflow.com/questions/tagged/infor-wms | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 110 | https://your-tenant.infor.com/api/v1/health | NETWORK 网络/代理连接失败 |
| 113 | https://your-tenant.infor.com/api/v1/userinfo | NETWORK 网络/代理连接失败 |
| 127 | https://docs.infor.com/ln/10.5/en-us/lnolh/help/tt/errors/overview.html | OK HTTP 200 |
| 128 | https://docs.infor.com/m3/core/latest/en-us/useradminlib_cloud/default.html | OK HTTP 200 |
| 129 | https://docs.infor.com/ionapi/2021-x/en-us/ionapiag_cloud/default.html | OK HTTP 200 |
| 130 | https://docs.infor.com/wms/latest/en-us/ | DEAD HTTP 404 |
| 136 | https://community.infor.com/ | OK HTTP 200 |
| 137 | https://stackoverflow.com/questions/tagged/baan | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 138 | https://stackoverflow.com/questions/tagged/infor-m3 | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 139 | https://stackoverflow.com/questions/tagged/infor-ion | BLOCKED HTTP 403（反爬/权限，需人工确认） |

### `docs/troubleshooting/wms-error-codes.md`（3/10 可达）

| 行 | URL | 状态 |
|----|-----|------|
| 26 | https://jsonlint.com/ | OK HTTP 200 |
| 188 | https://your-wms-tenant.infor.com/wms/api/v1/health | NETWORK 网络/代理连接失败 |
| 192 | https://your-wms-tenant.infor.com/wms/api/v1/items/10001 | NETWORK 网络/代理连接失败 |
| 195 | https://your-wms-tenant.infor.com/wms/api/v1/orders/outbound | NETWORK 网络/代理连接失败 |
| 207 | https://docs.infor.com/wms/latest/en-us/ | DEAD HTTP 404 |
| 208 | https://developer.infor.com/hub/apis | OK HTTP 200 |
| 209 | https://docs.infor.com/wms/latest/en-us/ | DEAD HTTP 404 |
| 215 | https://community.infor.com/ | OK HTTP 200 |
| 216 | https://stackoverflow.com/questions/tagged/infor-wms | BLOCKED HTTP 403（反爬/权限，需人工确认） |
| 217 | https://www.infor.com/ | ERROR TooManyRedirects: Exceeded 30 redirects. |
