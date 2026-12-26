# 数据来源与口径说明

本项目是面向零基础学习者的电商全链路实操学习台与经营模拟器。页面中的规则、平台、物流、流量与市场数据均来自公开资料，核验截止日期为 **2026-12-25**。平台费率、保证金、规则和行情会持续变化，实际经营请以平台官方后台和现行法律法规为准。

- 规则与法律引用仅用于学习与经营决策参考，不构成法律、财税或投资建议。
- 模拟器中的商品售价、供应商报价、销量、竞争与受众折算属于教学估算或公开数据归一化，不是实时报价，也不代表真实收益承诺。
- 页面中的外部链接指向公开信息来源；若来源页面调整或失效，欢迎提交 Issue 补充更新。

## 一、电商全流程问题与解法图谱来源（69 条）

### 法律法规（16 条）

- [国家法律法规数据库](https://flk.npc.gov.cn/)：消费者权益保护法、电子商务法、广告法、产品质量法、价格法、民法典原文
- [消费者权益保护法（市场监管总局）](https://www.samr.gov.cn/zfjcj/tzgg/art/2023/art_615af9ed6bcd4974bf853dd2e02bc663.html)：第 24 条质量退换、第 25 条七日无理由及例外
- [快递暂行条例（中国政府网 2025 修订）](https://www.gov.cn/zhengce/content/202504/content_7019786.htm)：快件延误、丢失、损毁、短少的赔偿责任
- [快递暂行条例（市场监管总局 2026 第三次修订）](https://www.samr.gov.cn/zw/zfxxgk/fdzdgknr/bgt/art/2023/art_ccea5d29862840979d0ff2304edabbb2.html)：截至 2026 年 12 月现行文本，含保价与未保价赔偿规则
- [网络交易平台规则监督管理办法](https://www.gov.cn/gongbao/2026/issue_12666/202604/content_7065115.html)：2026 年 2 月 1 日施行，第 27 条禁止强制商家承担退款不退货
- [明码标价和禁止价格欺诈规定](https://www.gov.cn/gongbao/content/2022/content_5699926.htm)：虚假折价、先涨后降、价格承诺不履行等价格欺诈情形
- [国家市场监督管理总局](https://www.samr.gov.cn/)：网络交易监管、产品质量、广告与价格监管规章
- [全国 12315 平台](https://www.12315.cn/)：消费者投诉举报官方入口与处理进度查询
- [国家邮政局](https://www.spb.gov.cn/)：快递服务标准、申诉渠道与行业监管
- [最高人民法院](https://www.court.gov.cn/)：网络消费纠纷司法解释与典型案例
- [国家税务总局](https://www.chinatax.gov.cn/)：发票管理、电子商务税收与纳税信用
- [国家互联网信息办公室](https://www.cac.gov.cn/)：个人信息保护、数据安全与网络交易数据合规

- [网络交易平台规则监督管理办法（市场监管总局 2026）](https://www.samr.gov.cn/wljys/gzzd/art/2026/art_74b094e2fda240cbada023e223bc25bb.html)：2026-02-01 施行；平台不得强制商家承担退款不退货、强制开通非必需服务或强制促销，不得收取不合理费用
- [直播电商监督管理办法（中国政府网公报 2026）](https://www.gov.cn/gongbao/2026/issue_12666/202604/content_7065114.html)：2025-12-18 公布、2026-02-01 施行；明确直播电商平台、直播间运营者、主播与 MCN 的责任边界
- [网络交易监督管理办法（市场监管总局 PDF）](https://www.samr.gov.cn/cms_files/filemanager/1647978232/attach/20253/4cf5d392ec5e46db815ddc51a242be1f.pdf)：禁止虚构交易、编造评价、误导展示；未经消费者同意不得发送商业性信息
- [市场监管总局：构建互利共赢的平台治理机制（2026-01）](https://www.samr.gov.cn/xw/mtjj/art/2026/art_2760b4ed6e14466fbde7f64bc3a9dea7.html)：治理滥用仅退款、强制运费险、全网最低价等损害商家权益的问题

### 国内平台规则（11 条）

- [淘宝规则中心](https://rulechannel.taobao.com/)：争议处理、发货规范、评价与市场管理规则
- [天猫规则](https://rule.tmall.com/)：天猫商家售后、赔付、价保与违规规则
- [京东规则中心](https://rule.jd.com/)：开放平台售后管理、发货时效与纠纷处理
- [抖音电商学习中心：发货超时违规处理](https://school.jinritemai.com/doudian/wap/article/aHwH9wK4Je2N)：2026 年 8 月规则说明：超时扣款区间与处置措施
- [抖音电商学习中心：售后争议处理总则（意见征集）](https://school.jinritemai.com/doudian/web/articlev0/aJsrmz8ggKea)：少件、破损、质量问题、假冒的举证责任分配
- [抖音电商学习中心：发货规范与时效](https://school.jinritemai.com/doudian/wap/article/107820)：48 小时发货、24 小时揽收、跨境与预售时效
- [淘宝教育：商品缺货发不了怎么办](https://daxue.taobao.com/information/detail.jhtml?spm=a1z14.29162303.info.1.1fca57e67vYjFR&id=1197)：缺货报备条件与 10%/15% 赔付口径
- [拼多多商家后台](https://mms.pinduoduo.com/)：售后服务规则、36 小时处理窗口与争议举证入口
- [快手电商学习中心](https://school.kuaishou.com/)：售后规则、违规管理与商家课程
- [小红书商家学习中心](https://school.xiaohongshu.com/)：商家规则、售后协商与店铺分

- [抖音电商学习中心：售后争议处理总则](https://school.jinritemai.com/doudian/web/articlev0/101834)：2026-11-30 版；运费按谁过错谁承担，价保、试用等承诺有歧义时按有利于消费者解释

### 海外平台规则（8 条）

- [Amazon Seller Central: A-to-z Guarantee](https://sellercentral.amazon.com/help/hub/reference/G200379860)：买家保障索赔的适用情形与卖家举证要求
- [eBay Money Back Guarantee](https://www.ebay.com/help/policies/ebay-money-back-guarantee-policy/ebay-money-back-guarantee-policy?id=4210)：未收到货、与描述不符的退款保障与时限
- [Walmart Marketplace](https://marketplace.walmart.com/)：卖家履约、退货与绩效标准入口
- [Shopify: Refund orders](https://help.shopify.com/en/manual/orders/refund-orders)：独立站退款、退货与库存回补操作
- [Shopee Help Center](https://help.shopee.com/)：退货退款、运输损坏与卖家保护政策
- [TikTok Shop Seller Center](https://seller-us.tiktok.com/)：履约时效、退货退款与违规管理
- [AliExpress Seller Center](https://sell.aliexpress.com/)：跨境卖家发货、纠纷与售后规则
- [美国 FTC 邮购与电话订购规则](https://www.ecfr.gov/current/title-16/chapter-I/subchapter-D/part-435)：跨境美国站延迟发货必须通知买家并提供取消选项

### 物流理赔（11 条）

- [顺丰速运](https://www.sf-express.com/chn/sc)：保价、理赔流程与运单条款
- [京东物流](https://www.jdl.com/)：时效承诺、保价与破损丢失理赔
- [中通快递](https://www.zto.com/)：运单条款与客服申诉入口
- [圆通速递](https://www.yto.net.cn/)：查询、投诉与理赔入口
- [申通快递](https://www.sto.cn/)：运单查询与售后客服
- [韵达速递](https://www.yundaex.com/)：查询、投诉与保价说明
- [德邦快递](https://www.deppon.com/)：大件保价、理赔与签收规则
- [EMS 中国邮政速递物流](https://www.ems.com.cn/)：邮件查询、保价与申诉
- [DHL Express](https://www.dhl.com/cn-en/home/express.html)：国际快递理赔、关税与附加费说明
- [FedEx](https://www.fedex.com/zh-cn/home.html)：索赔时限、申报价值与清关资料
- [UPS](https://www.ups.com/cn/zh/Home.page)：申报价值、理赔与跨境清关规则


### 财税与海关（6 条）

- [互联网平台企业涉税信息报送规定（国务院令第 810 号）](https://www.gov.cn/zhengce/content/202506/content_7029052.htm)：平台按规定向税务机关报送平台内经营者和从业人员的身份信息、收入信息
- [国家税务总局：互联网平台企业报送涉税信息有关事项公告](https://fgk.chinatax.gov.cn/zcfgk/c100012/c5241477/content.html)：平台按季度报送经营者身份与收入信息，2025 年 10 月首次报送，逾期或错误需更正
- [国家税务总局：税务提示网店主播防涉税风险（2026-08）](https://www.chinatax.gov.cn/chinatax/n810219/n810780/c5251847/content.html)：建议商家导出全部平台收入明细与全部收款账户流水核对，收入申报不足的依法更正
- [海关总署：跨境电商出口模式与备案问答（2026-12）](http://www.customs.gov.cn/customs/2026-12/04/article_2026120414082126832.html)：9610 直发、9710 B2B、9810 海外仓、1210 保税出口的适用条件与三单匹配要求
- [中山跨境电商公共服务平台：跨境电商业务指引（2026 年版）](https://www.zhongshaneport.com/uploads/1/file/ueditor/202601/1767595296526009800.pdf)：9610 无票免税、综试区企业所得税核定征收、9810 海外仓退税等政策梳理
- [上海企业出海综合服务平台：跨境电商低值订单履约合规研究（2026-12）](https://desk.sh.gov.cn/zxfw/yjbg/fxbg/20261211/1d17be90967946668d18a72bff9e4cb5/f1a864b3bec54666817800aaf31ed541.pdf)：美国暂停 800 美元以下 de minimis 免税；欧盟 2026-07-01 起按每项商品征 3 欧元临时关税，2026-11-01 起加收 2 欧元处理费

### 市场与经营调研（17 条）

- [TrendForce：NAND Flash / Memory Card 现货价](https://www.trendforce.com.tw/price/flash/flash_contract)：2026-12-14：MicroSD 64GB 均价周跌 8.99%；NAND 合约价 2026 年 11 月转跌，存储卡价格波动剧烈。
- [Circuit Digest：MLC NAND 合约价转跌（引 TrendForce）](https://circuitdigest.com/news/memory-prices-show-a-first-crack-mlc-nand-contract-prices-fall-while-dram-still-inches-up)：2026-12：内存卡/USB 常用的 MLC NAND 合约价下滑；零售传导有滞后，库存承担跌价风险。
- [雨果跨境：亚马逊服饰换季与生命周期](https://m.cifnews.com/news/0a3677850a74)：美国站服饰 52 个细分品类中 44 个有年度周期；连衣裙峰谷比 5.3、泳装 4.3、太阳镜 2.0（公开样本）。
- [国家统计局：2025 年社会消费品零售总额](https://www.stats.gov.cn/sj/zxfbhjd/202601/t20260119_1962323.html)：2025 实物商品网上零售额 130,923 亿元、增 5.2%；吃类 +14.5%、穿类 +1.9%、用类 +4.1%。
- [商务部：《2025 年中国电子商务发展核心数据》](https://dzswgf.mofcom.gov.cn/news/5/2026/10/1791960333352.html)：服装鞋帽针纺织品是实物商品网上零售额占比最高的品类（约 19.5%）。
- [中金财富：跨境电商服饰鞋包占出口 21.8%](https://mkt.ciccwm.com/cc-content/detail/cms_3b12efdf390642dab7a3b951fd24fa3c?channel=db)：2025 年跨境电商出口：服饰鞋包及珠宝配饰 21.8%，数码产品及配件 16.5%，家用办公电器及配件 14.3%。
- [华泰证券：全球服鞋零售 1.7 万亿美元](https://finance.sina.com.cn/stock/stockzmt/2026-08-19/doc-ininuzkx7102079.shtml)：2025 全球服鞋零售约 1.7 万亿美元、线上 6,064 亿美元；中国服装跨境电商出口 7,620 亿元。
- [经济日报：汽车配件配饰消费（京东数据）](https://paper.ce.cn/pad/content/202511/06/content_323193.html)：车载电器、装饰、充电装备成交额居前；26–35 岁占成交额最高，受众集中在有车/爱车圈层。
- [中国汽车工业协会：《2025 中国汽车后市场年度发展报告》](https://pdf.dfcfw.com/pdf/H3_AP202607191827099665_1.pdf)：全国汽车保有量突破 3.5 亿辆；后市场维保产值约 1.0–1.2 万亿元，增速平稳、竞争加剧。
- [光明网：中国电商平台品牌商家生态研究报告 2026](https://economy.gmw.cn/2026-06/18/content_38836646.htm)：47.68% 商家反馈流量成本高，44.37% 停投销量断崖式下跌，92.05% 希望更多免费自然流量入口。
- [新浪财经：派代《2025 年电商生存调查》](https://finance.sina.com.cn/wm/2026-05-28/doc-inhznkuh0007582.shtml)：超过 30% 商家亏损、超过 30% 利润仅 0–5%，78% 把流量成本高列为挤压利润首要原因。
- [央广网：2025 双 11 电商综合退货率 61.5%](https://news.cnr.cn/native/gd/kx/20260111/t20260111_527490319.shtml)：服装直播退货率超 80%、女装 50%–60%；一件 150 元服装净利约 15 元，一次退货可能吃掉多次销售利润。
- [BCG：How Consumers Are Using AI to Shop and Buy（2026-12）](https://www.bcg.com/publications/2026/how-consumers-use-ai-to-shop-and-buy)：近 1/3 消费者在购买决策中使用 AI；AI 重度用户约 70% 买推荐；52% 信任 AI 推荐；近 40% 愿意让 AI 代为购买。
- [IBM：2026 年消费者调研（中国）](https://www.ibm.com/downloads/documents/cn-zh/153d3d3ba44fa7db)：中国 44% 消费者用 AI 研究商品、38% 用 AI 看评价、38% 用来找折扣。
- [Ipsos：走向 Agentic Commerce](https://www.ipsos.com/sites/default/files/ct/publication/documents/2026-11/%E8%B5%B0%E5%90%91Agentic%20Commerce_1022.pdf)：AI 引荐流量转化率比普通搜索高近 50%、客单价高 14%，但商品信息需可被 AI 读懂。
- [国务院公报：《网络交易平台规则监督管理办法》](https://www.gov.cn/gongbao/2026/issue_12666/202604/content_7065115.html)：2026-02-01 施行：不得强制商家承担退款不退货、强制促销、收取不合理费用。
- [国家互联网信息办公室（AI 内容标识等规定）](https://www.cac.gov.cn/)：《人工智能生成合成内容标识办法》自 2025-09-01 施行，AI 生成合成内容需按规定添加标识。

## 二、平台图谱来源（30 条）

- [ECDB / Statista｜2025 全球平台 GMV 估算](https://www.statista.com/chart/36346/the-worlds-largest-e-commerce-platforms-by-gmv/)
- [Semrush｜2026 年网站流量概览](https://www.semrush.com/website/amazon.com/overview/)
- [Virtina｜2026-07 全球电商访问量汇总（Semrush 数据）](https://virtina.com/best-ecommerce-websites)
- [QuestMobile｜2026 双十一电商洞察](https://36kr.com/p/4063294211150722)
- [QuestMobile｜2026 上半年 App 用户规模 TOP30](https://finance.sina.com.cn/tech/discovery/2026-08-04/doc-inimcxxp2069391.shtml)
- [Momentum Works｜东南亚电商 2026](https://thelowdown.momentum.asia/wp-content/uploads/2026/04/Embargoed-Press-release-Momentum-Works-Ecommerce-in-SEA-2026.pdf)
- [Ecomgi｜欧洲 Marketplaces 2026](https://www.ecomgi.com/estudios/marketplaces-europa-2026)
- [Mercado Libre｜2025 年度业绩](https://news.mercadolibre.com/en/financial-results-fourth-quarter-2025)
- [Sea Limited｜2025 年度业绩](https://cdn.sea.com/investor/4Q2025/JcKns4LaJC8bxcQdJwXz/2026.03.03%20Sea%20Fourth%20Quarter%20and%20Full%20Year%202025%20Results.pdf)
- [Ozon｜2025 年度业绩](https://ir.ozon.com/ru/sth/f31836ed)
- [Zalando｜2025 年度关键数据](https://corporate.zalando.com/en/investor-relations/key-figures-2025)
- [Allegro｜2025 年度业绩](https://about.allegro.eu/wp-content/uploads/2026/03/Allegro-Q4-2025-Press-release.pdf)
- [Etsy｜2025 第四季度及全年业绩](https://www.nasdaq.com/press-release/etsy-inc-reports-fourth-quarter-and-full-year-2025-results-2026-02-19)
- [Meesho｜FY2025-26 年报](https://static-assets.meesho.com/investor-relations/1787564273057/AnnualReportFY2025-26.pdf)
- [NAVER｜2025 第四季度业绩](https://www.navercorp.com/api/article/read/197f039a-83a5-4cdd-be24-02f61a5c003c/4Q25_Naver_Earnings_ENG_vFF.pdf)
- [Vinted｜2025 GMV 与估值报道](https://www.gurufocus.com/news/8820572/vinted-valuation-hits-8-billion-as-gmv-jumps-47-in-2025)
- [Coupang｜2025 第三季度业绩](https://ir.aboutcoupang.com/news-events/news/news-details/2025/Coupang-Announces-Results-for-Third-Quarter-2025/default.aspx)
- [ECDB｜Trendyol 2025 GMV](https://ecdb.com/resources/sample-data/retailer/trendyol)
- [美团｜2025 Q2 财报与闪购数据](https://www.meituan.com/news/NN250827125003917)
- [36氪｜即时零售与闪购 GMV](https://m.36kr.com/p/3841232234875145)
- [京东｜商家规则与入驻](https://helpcenter.jd.com/vender/issue/1000-44344.html)
- [抖店｜保证金与入驻规则](https://school.jinritemai.com/doudian/wap/article/101830)
- [Ecommerce Manager｜主流平台费率与卖家适配参考](https://ecommercemanager.co/ecommerce-marketing/the-15-best-ecommerce-marketplaces-to-sell-on-matched-to-your-product-margin-and-buyer/)
- [Digital in Asia｜亚洲电商平台追踪 2026-05](https://digitalinasia.com/2026/05/07/asia-ecommercemarketplace-tracker/)
- [快手｜2026 第二季度及中期业绩](https://ir.kuaishou.com/zh-hans/node/11711/pdf)
- [Dataintelo｜二手商品市场报告（闲鱼 MAU）](https://dataintelo.com/report/second-hand-products-market)
- [新浪财经｜东南亚电商 2025 年 GMV 报告](https://finance.sina.cn/2026-04-14/detail-inhunavz9108361.d.html)
- [Globegraphy｜各区域 Top 5 平台](https://www.globegraphy.com/pl/reports/top5-platforms/)
- [DataReportal｜Digital 2026 Global Overview](https://datareportal.com/reports/digital-2026-global-overview-report/)
- [36氪｜TikTok Shop 东南亚独立 App](https://eu.36kr.com/zh/p/4073508369716097)

## 三、货源平台图谱来源（66 条）

- [Semrush｜1688.com 2026-11 流量](https://zh.semrush.com/website/1688.com/overview/)
- [Semrush｜Alibaba.com 2026-11 流量](https://www.semrush.com/website/alibaba.com/overview/)
- [Semrush｜IndiaMART 2026-11 流量](https://es.semrush.com/website/indiamart.com/overview/)
- [Semrush｜DHgate 2026-11 流量](https://www.semrush.com/website/dhgate.com/overview/)
- [Semrush｜Made-in-China.com 2026-11 流量](https://www.semrush.com/website/made-in-china.com/overview/)
- [Semrush｜Faire 2026-11 流量](https://www.semrush.com/website/faire.com/overview/)
- [Semrush｜TradeIndia 2026-11 流量](https://www.semrush.com/website/tradeindia.com/overview/)
- [Semrush｜CJ Dropshipping 2026-11 流量](https://www.semrush.com/website/cjdropshipping.com/overview/)
- [Semrush｜Kompass 2026-11 流量](https://www.semrush.com/website/kompass.com/overview/)
- [Semrush｜Thomasnet 2026-11 流量](https://www.semrush.com/website/thomasnet.com/overview/)
- [Semrush｜Global Sources 2026-11 流量](https://www.semrush.com/website/globalsources.com/competitors/)
- [Semrush｜DirectIndustry 2026-11 流量](https://www.semrush.com/website/directindustry.com/overview/)
- [Semrush｜Qogita 2026-11 流量](https://www.semrush.com/website/qogita.com/competitors/)
- [Semrush｜Europages 英法西子站 2026-11 流量](https://www.semrush.com/website/europages.co.uk/overview/)
- [Semrush｜Ankorstore 2026-11 流量](https://www.semrush.com/website/ankorstore.com/competitors/)
- [Semrush｜义乌购 2026-11 流量](https://www.semrush.com/website/yiwugo.com/overview/)
- [Semrush｜香港进口出口站点榜 2026-11](https://www.semrush.com/trending-websites/hk/import-and-export)
- [Semrush｜Spocket 2026-10 流量](https://www.semrush.com/website/spocket.co/competitors/)
- [Semrush｜Orderchamp 2026-11 流量](https://es.semrush.com/website/orderchamp.com/overview/)
- [Semrush｜EC21 2026-11 流量](https://www.semrush.com/website/ec21.com/overview/)
- [Semrush｜搜款网 2026-11 流量](https://www.semrush.com/website/vvic.com/overview/)
- [Semrush｜TradeKey 2026-11 流量](https://www.semrush.com/website/ec21.com/competitors/)
- [Semrush｜SaleHoo 2026-11 流量](https://www.semrush.com/website/salehoo.com/competitors/)
- [MRRTrack｜Zendrop 2026-11 流量估算](https://mrrtrack.com/saas/zendrop.com)
- [阿里巴巴集团｜2026 财务年度报告（繁体中文版）](https://data.alibabagroup.com/ecms-files/1514443390/d15d9f78-5ca8-4704-aaa7-c6dc5c1db674/%E9%98%BF%E9%87%8C%E5%B7%B4%E5%B7%B4%E9%9B%86%E5%9B%A2%E6%8E%A7%E8%82%A1%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B82026%E8%B4%A2%E5%8A%A1%E5%B9%B4%E5%BA%A6%E6%8A%A5%E5%91%8A%EF%BC%88%E7%B9%81%E4%BD%93%E4%B8%AD%E6%96%87%E7%89%88%EF%BC%89.pdf)
- [1688｜哇噢快返规则与起订说明](https://www.1688.com/wiki/zh/WKfjtjy54r71ts)
- [EcomEye｜2026 中国购物 App 与 1688 MAU 估算](https://ecomeye.com/china/10-china-online-shopping-apps/)
- [义乌购｜平台介绍与运营数据](https://www.yiwugo.com/about/detail/1901/1.html)
- [Chinagoods｜义乌小商品城平台介绍](https://m.chinagoods.com/articles/20261016144070)
- [小商品城｜投资者关系活动记录 2026-09](http://notice.10jqka.com.cn/api/pdf/7daf8bea917855b8.pdf)
- [小米应用商店｜搜款网应用介绍](https://m.app.mi.com/details?id=com.weisheng.vvic)
- [搜狐｜28 个电商常用批发货源网站](https://m.sohu.com/coo/sg/786945025_121123886)
- [包牛牛｜白沟箱包货源平台](https://www.bao66.cn/)
- [雨果跨境｜做电商或跨境电商常用货源网站](https://www.cifnews.com/article/118913)
- [91家纺网｜今日数据与首页](http://91jf.com.cn/index.html)
- [生意网｜平台代发服务与织里档口规模](https://www.3e3e.cn/help/getContent/429)
- [AsiaECS｜卖货拿货的 40 个网站汇总](https://www.asiaecs.com/blog-index-detail-1086.html)
- [惠农网｜官网入口与平台介绍](https://news.cnhnb.com/qw/2026050619.html)
- [一亩田｜常见问题与平台规模](https://www.ymt.com/faq)
- [ZKH Group｜2025 财年业绩公告](https://www.nasdaq.com/press-release/zkh-group-limited-announces-fourth-quarter-and-fiscal-year-2025-unaudited-financial)
- [上海证券报｜震坤行 2025 年客户与 SKU 数据](http://www.cnstock.com/commonDetail/655492)
- [Faire｜官网与品牌规模](https://www.faire.com/fr-fr/)
- [Shopify UK｜16 Best Wholesale Marketplaces（2026-11）](https://www.shopify.com/uk/blog/wholesale-marketplace)
- [Shopify Enterprise｜Largest B2B Marketplaces](https://www.shopify.com/za/enterprise/blog/largest-b2b-marketplaces)
- [Alibaba Seller｜Global B2B Influence Guide 2026](https://seller.alibaba.com/blogs/2026/global/b2b-ecommerce/alibaba-com-global-influence-guide-2026)
- [Alibaba Seller｜Low MOQ Wholesale Websites 2026](https://seller.alibaba.com/businessblogs/10-best-wholesale-websites-for-startups-with-low-moq-2026-px002dnbr)
- [Alibaba Seller｜Safest B2B Sourcing Platforms 2026](https://seller.alibaba.com/businessblogs/safest-b2b-sourcing-platforms-supplier-vetting--trust-ratings-compared-2026-px002dh4y)
- [Alibaba Seller｜Wholesale Platform Choice 2026](https://seller.alibaba.com/businessblogs/choosing-a-wholesale-platform-in-2026-marketplace-saas-or-your-own-store-px002dnaf)
- [Alibaba Seller｜US Wholesale Platforms Fees & Protection 2026](https://seller.alibaba.com/businessblogs/10-best-wholesale-platforms-for-us-retailers-fees-buyer-protection-and-supplier-ratings-compared-2026-px002dp2x)
- [Creoate｜卖家佣金与结算规则](https://www.creoate.com/blog/brand-statement-payments-creoate)
- [Creoate｜Wholesale Marketplaces 对比与平台规模](https://www.creoate.com/blog/best-wholesale-marketplaces)
- [Ankorstore｜平台对零售商的价值与品牌规模](https://blog.ankorstore.com/ankorstore-benefits-retailers/)
- [European Purpose｜欧洲批发平台 Qogita 说明](https://europeanpurpose.com/category/wholesale-marketplaces)
- [JOOR｜平台买手、品牌与覆盖市场](https://www.joor.com/industry/swimwear)
- [JOOR Discover｜品牌买手名录与佣金说明](https://zh.joor.com/marketplace)
- [IndiaMART｜Q4 FY26 业绩演示](https://investor.indiamart.com/files/IndiaMART_Q4FY26_Earnings_Presentation_%20v9.pdf)
- [外贸先生｜十大 B2B 平台流量与特点对比](https://www.globalsir.com/b2blist/)
- [EC21｜官网会员、产品与买家规模](https://www.ec21.com/)
- [GTSetu｜Global Sources 替代平台评估](https://gtsetu.com/blogs/alternatives-to-global-sources/)
- [Wonnda｜B2B Marketplaces 概览](https://wonnda.com/magazine/b2b-marketplaces/)
- [Ecopy｜Best Dropshipping Suppliers USA 2026](https://ecopy.app/blog/best-dropshipping-suppliers-usa/)
- [Catalist AI｜B2B Wholesale Marketplace Comparison 2026](https://catalistai.com/blog/b2b-wholesale-marketplace-comparison-2026/)
- [CJ Dropshipping｜官网](https://www.cjdropshipping.com/)
- [Spocket｜官网](https://www.spocket.co/)
- [SaleHoo｜官网](https://www.salehoo.com/)
- [Zendrop｜官网](https://www.zendrop.com/)

## 四、流量转化图谱来源（54 条）

- [Baymard Institute：Cart & Checkout UX Research](https://baymard.com/research/checkout-usability?category=sales)（Baymard，证据等级 B）：2025-09-22 汇总 50 项研究：平均购物车放弃率 70.22%，结账体验优化预计可为大型电商提升 35.26% 转化。
- [Amazon Seller Central：A+ Content 创建指南](https://sellercentral.amazon.com/help/hub/reference/external/GLG4RQK2Y2RJADU4)（Amazon Seller Central，证据等级 A）：A+ 基础与高级内容免费、无需额外资格，用于图文、对比表与品牌故事展示。
- [Amazon Seller Central：Create a coupon](https://sellercentral.amazon.se/gp/help/external/help.html?itemID=202189350&language=en_GB)（Amazon Seller Central，证据等级 A）：优惠券对专业卖家开放，折扣 5%–80%（部分站点 5%–50%），预算 100–1000 万美元，持续 1–90 天。
- [Amazon Seller Central：Amazon Vine](https://sellercentral.amazon.com/help/hub/reference/external/92T8UV339NZ98TN)（Amazon Seller Central，证据等级 A）：Vine 需专业卖家、品牌注册、FBA 且评论少于 30 条；费用分 0、75、200 美元三档（官方页面口径）。
- [Amazon Seller Central：Product image requirements](https://sellercentral.amazon.com/help/hub/reference/external/G1881?itemid=200381250)（Amazon Seller Central，证据等级 A）：主图与辅图的尺寸、背景和展示规范；建议最长边 1000 像素以上以启用缩放。
- [Omnisend：Email marketing benchmarks](https://www.omnisend.com/blog/email-marketing-benchmarks/)（Omnisend，证据等级 B）：2025 年电商邮件样本：平均打开率约 30.22%，自动邮件点击转化约 27.05%–31.2%，群发约 7.69%–9.0%。
- [Omnisend：2026 Ecommerce Marketing Report](https://www.omnisend.com/resources/reports/2026-ecommerce-marketing-report/)（Omnisend，证据等级 B）：样本报告：自动化邮件、SMS、Push 点击转化显著高于群发；打开率与点击转化均为样本口径。
- [万堂书院：关键词推广人群溢价功能](https://shuyuan.taobao.com/?pos=1#!/knowledge/detail/index?id=31576)（阿里妈妈，证据等级 A）：万相台无界版关键词推广的官方产品说明，关键词可叠加人群溢价。
- [阿里妈妈 2026 年 618 战报：万相台 AI 无界](https://www.ithome.com/0/966/863.htm)（艾瑞网，证据等级 B）：公开报道口径：618 期间万相台 AI 无界带动关键词推广 ROI 同比提升 30%、人群推广 ROI 同比提升 27%。
- [阿里妈妈内容营销：超级直播与短直联动](https://www.voc.com.cn/news/202610/34124658.html)（华声在线，证据等级 B）：公开报道口径：超级直播、超级短视频等产品及“投放效果提升 40%”的平台案例。
- [拼多多营销书院：商品推广课程](https://shuyuan.pinduoduo.com/courseDetail/1758)（拼多多，证据等级 A）：商品推广按曝光计费，支持按净目标投产比或净成交出价，系统按目标优化。
- [京准通 App Store 产品介绍](https://apps.apple.com/cn/app/%E4%BA%AC%E5%87%86%E9%80%9A/id1255827379)（京东 / App Store，证据等级 B）：京准通覆盖搜索、推荐、购物触点等广告场景与移动端管理工具。
- [巨量千川：产品简介](https://qianchuan.jinritemai.com/docs/help/11747/213216)（巨量千川，证据等级 A）：官方帮助文档：短视频与直播电商的一体化营销推广平台。
- [巨量千川：小店随心推](https://qianchuan.jinritemai.com/docs/help/12781/238447)（巨量千川，证据等级 A）：APP 端极简投放，支持直播间进入、商品点击、粉丝提升等目标。
- [抖音电商学习中心：直播全域投放](https://school.jinritemai.com/doudian/wap/article/aJpvpMFYyQzM?from_school=1&should_full_screen=1&should_hide_bottom_nav=1)（抖音电商，证据等级 A）：以直播间整体支付 ROI 为优化目标，不区分付费与自然流量，可带动自然流量。
- [淘宝直播：品牌内容营销解决方案](https://www.taobao.com/markets/daren/brand)（淘宝直播，证据等级 A）：品牌直播、内容营销与达人合作官方入口。
- [小红书蒲公英：品牌与博主内容合作平台](https://pgy.xiaohongshu.com/)（小红书蒲公英，证据等级 A）：提供博主筛选、邀约、投中加热与投后复盘的一体化合作平台。
- [蒲公英帮助中心：合作交易模式说明](https://pgy.xiaohongshu.com/help/detail?id=365934c681f69e354bd38835492e1e8f&userType=4)（小红书蒲公英，证据等级 A）：支持定制、招募、共创等交易模式，定制为一口价，共创按 CPM 效果结算。
- [磁力学堂：电商课程中心](https://knowledge.e.kuaishou.com/course-center)（快手磁力引擎，证据等级 A）：快手官方营销学习平台，覆盖磁力金牛、直播与短视频投放课程。
- [淘宝规则中心](https://rulechannel.taobao.com/)（淘宝，证据等级 A）：平台营销、预售、评价、支付与商品发布规则的官方查询入口。
- [淘宝教育：评价有礼规则解读](https://daxue.taobao.com/information/detail.jhtml?id=1209)（淘宝教育，证据等级 A）：合规评价激励仅可奖励真实图文或视频分享，不得以物质或金钱承诺诱导好评。
- [Shopify Help：Discount types](https://help.shopify.com/en/manual/discounts/discount-types)（Shopify，证据等级 A）：金额、百分比、买 X 送 Y、免运费折扣及门槛组合规则。
- [Shopify Help：Recovered abandoned checkouts](https://help.shopify.com/en/manual/promoting-marketing/create-marketing/abandoned-checkouts)（Shopify，证据等级 A）：弃单挽回自动化与默认等待 10 小时等配置说明。
- [Shopify Help：Create and manage subscription plans](https://help.shopify.com/en/manual/products/purchase-options/subscriptions/shopify-subscriptions/manage-subscriptions/add-edit-plans)（Shopify，证据等级 A）：订阅计划可设置折扣、配送频率、计费日与订阅规则。
- [Shopify Help：Return rules](https://help.shopify.com/zh-CN/manual/fulfillment/managing-orders/returns/return-rules)（Shopify，证据等级 A）：可设置 14、30、90 天等退货期限、退货运费与退货手续费规则。
- [Shopify Help：Payments](https://help.shopify.com/en/manual/payments)（Shopify，证据等级 A）：支付服务商、本地支付方式与结账支付设置说明。
- [Shopify Blog：Checkout process optimization](https://www.shopify.com/hk-en/blog/checkout-process-optimization)（Shopify，证据等级 B）：引用 Baymard 数据，说明结账流程复杂度、额外费用与强制注册对弃单的影响。
- [Shopify Help：Adding keywords for SEO](https://help.shopify.com/en/manual/promoting-marketing/seo/adding-keywords)（Shopify，证据等级 A）：商品标题、页面标题、描述与图片替代文本的搜索优化说明。
- [Klaviyo Help：How to create an abandoned cart flow](https://klaviyo.zendesk.com/hc/en-us/articles/115002779411-How-to-create-an-abandoned-cart-flow)（Klaviyo，证据等级 A）：建议首封在开始结账后 2–4 小时发送，第二封在 20–48 小时后发送。
- [企业微信官网：客户联系与客户群](https://work.weixin.qq.com/)（企业微信，证据等级 A）：客户联系、客户群、客户朋友圈与微信客服官方入口。
- [企业微信帮助中心：客户群管理](https://open.work.weixin.qq.com/help/wap/detail?docid=14712)（企业微信，证据等级 A）：客户群人数上限 500 人，支持群发、分配与离职继承等管理能力。
- [微信开放文档：小程序订阅消息](https://developers.weixin.qq.com/miniprogram/dev/framework/open-ability/subscribe-message-overview.html)（微信开放社区，证据等级 A）：一次性订阅与订阅制消息的发送规则，需用户主动订阅。
- [微信开放文档：会员卡管理](https://developers.weixin.qq.com/doc/subscription/guide/product/card/Membership_Cards/Manage_Member_Card.html)（微信开放社区，证据等级 A）：会员卡激活、积分与余额变动后赠券等接口说明。
- [Google Search Central：SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide?hl=zh-cn)（Google，证据等级 A）：内容应 helpful、readable、以用户问题为中心，标题与描述清晰准确。
- [Google Ads：A guide to keyword match types](https://ads.google.cn/intl/en_uk/home/resources/articles/guide-to-keyword-match-types/)（Google Ads，证据等级 A）：广泛、词组与完全匹配的定义，以及智能出价下的流量控制方式。
- [Google Ads API：Performance Max optimizations](https://developers.google.cn/google-ads/api/performance-max/optimizations)（Google Ads Developers，证据等级 A）：效果最大化广告跨 Search、YouTube、Display 等版位与素材优化说明。
- [Meta 开发者文档：Advantage+ Shopping Campaigns](https://developers.facebook.com/docs/marketing-api/advantage-shopping-campaigns?locale=zh_CN)（Meta，证据等级 A）：Advantage+ 智能购物广告的创意组合、受众与预算优化机制。
- [Meta Newsroom：New automation tools to increase sales](https://about.fb.com/news/2022/08/introducing-new-automation-tools-to-increase-sales-and-drive-growth/)（Meta，证据等级 B）：官方口径：Advantage+ 可自动优化最多 150 种创意组合；15 项 A/B 测试中单次购买成本低 12%。
- [TikTok Ads Help：Video Shopping Ads](https://ads.tiktok.com/help/article/getting-started-video-shopping-ads?lang=zh)（TikTok for Business，证据等级 A）：视频购物广告设置与商品选择说明，每个广告组最多可选 20 件商品。
- [TikTok Ads Manager User Guide](https://na.tiktokforbusiness.com/hubfs/ttam/TikTok_Ads_Manager_User_Guide.pdf)（TikTok for Business，证据等级 A）：TikTok 广告管理工具、受众、版位、素材与转化目标的官方指南。
- [Twilio Docs：WhatsApp Business Platform key concepts](https://www.twilio.com/docs/whatsapp/key-concepts?id=139)（Twilio，证据等级 A）：WhatsApp 商业消息模板分类、审核与 24 小时客服窗口等规则。
- [Awin 官网：Affiliate marketing network](https://www.awin1.com/)（Awin，证据等级 A）：官方口径：连接 3 万多个品牌与 100 多万推广伙伴，年促成 150 亿英镑以上收入。
- [impact.com 官网：Partnership management](https://www.impact.com.cn/)（impact.com，证据等级 A）：联盟营销与合作伙伴关系管理平台官方入口。
- [impact.com：Affiliate marketing](https://impact.com/affiliate-marketing/)（impact.com，证据等级 A）：按效果付费的联盟营销模式与伙伴类型说明。
- [阿里妈妈淘宝客](https://pub.alimama.com/)（阿里妈妈，证据等级 A）：淘宝客推广者与商家分销计划后台，按成交结算佣金。
- [HubSpot：Free Marketing Forms](https://www.hubspot.com/products/marketing/forms?hl=en)（HubSpot，证据等级 A）：免费表单工具，支持把提交同步到 CRM 与条件线索路由。
- [LinkedIn Sales Navigator：How to use](https://business.linkedin.com/sales-solutions/sales-navigator/how-to-use-linkedin-sales-navigator)（LinkedIn，证据等级 A）：50 多个筛选条件、保存线索、提醒与 10 亿以上会员库（官方口径）。
- [LinkedIn Sales Navigator：How to prospect](https://business.linkedin.com/sell/sales-navigator/how-to-prospect)（LinkedIn，证据等级 A）：目标客户筛选、互动与销售线索开发方法。
- [中国进出口商品交易会（广交会）官网](https://www.cantonfair.org.cn/)（广交会，证据等级 A）：广交会展会信息、采购商与参展商服务官方入口。
- [国家认证认可监督管理委员会](https://www.cnca.gov.cn/)（国家认监委，证据等级 A）：检验检测与认证认可政策、机构与证书查询的官方入口。
- [European Commission：CE marking](https://single-market-economy.ec.europa.eu/single-market/ce-marking_en)（欧盟委员会，证据等级 A）：CE 标志适用范围、合规责任与公告机构要求的官方说明。
- [1688 官网](https://www.1688.com/)（阿里巴巴，证据等级 A）：中国内贸批发与分销平台官方入口。
- [Alibaba.com 官网](https://www.alibaba.com/)（阿里巴巴，证据等级 A）：跨境 B2B 采购与批发平台官方入口。
- [有赞官网](https://www.youzan.com/)（有赞，证据等级 A）：门店与私域电商 SaaS 官方入口，支持小程序商城和导购工具。

## 五、模拟器市场参数与调研来源

模拟器「真实市场」页内置 17 条市场与经营调研来源（存储卡/NAND 行情、服饰季节性、跨境受众规模、流量成本、退货率、AI 购物行为、平台规则等），已一并列在「市场与经营调研」分组中。核心口径：

- **季节需求**：不同赛道按月份应用季节系数，服饰、户外、节日礼品等强季节品波动更明显。
- **存储卡行情**：5 款 MicroSD/SD 存储卡按 NAND 行情指数联动拿货成本与市场参考价；有货源库存承担涨跌，无货源按当天行情重算。
- **受众与竞争**：53 个赛道按国内外受众规模、竞争强度与季节系数折算需求；受众大不等于好卖，高竞争会稀释成交概率。
- **AI 买家**：离线概率模型结合价格、评分、运费险、库存、季节、竞争与存储卡行情给出是否购买；配置 OpenAI 兼容接口后，大模型仅改写买家口吻和顾问点评，是否成交与扣款仍由本地引擎判定。
- **利润与账本**：商品成本、运费、平台佣金、退款、广告、税费等为教学模拟参数，按页面填写值实时计算。
