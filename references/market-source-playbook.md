# 跨市场数据源指南

> 不同市场的公开信息分布在不同的平台上。以下是在各个市场寻找供应链瓶颈证据的具体路径。

---

## A股市场（沪深 + 北交所）

### 行情数据
| 数据类型 | 命令/来源 |
|---------|----------|
| 实时行情 | `westock-data quote sh600519` |
| K线 | `westock-data kline sz000001 --period day --limit 20` |
| 分时 | `westock-data minute sh600519` |
| 行业板块 | `westock-data sector --search 半导体` |

### 基本面
| 数据类型 | 命令/来源 |
|---------|----------|
| 公司简况 | `westock-data profile sh600519` |
| 财报多期 | `westock-data finance sh600519 --num 4` |
| 业绩预告 | `westock-data reserve sh600519` |
| 分红除权 | `westock-data dividend sh600519` |
| 股东结构 | `westock-data shareholder sh600519` |

### 资金与交易
| 数据类型 | 命令/来源 |
|---------|----------|
| 资金流向 | `westock-data asfund sh600519` |
| 龙虎榜 | `westock-data lhb sz000001`（仅沪深） |
| 大宗交易 | `westock-data blocktrade sz000001`（仅沪深） |
| 融资融券 | `westock-data margintrade sz000001`（仅沪深） |
| 筹码成本 | `westock-data chip sh600519`（仅A股） |

### 技术指标
| 分组 | 命令 |
|------|------|
| MACD | `westock-data technical sh600519 --group macd` |
| KDJ | `westock-data technical sh600519 --group kdj` |
| RSI | `westock-data technical sh600519 --group rsi` |
| 均线 | `westock-data technical sh600519 --group ma` |
| 布林带 | `westock-data technical sh600519 --group boll` |

### 特殊事件
| 类型 | 命令/来源 |
|------|----------|
| 停复牌 | `westock-data suspension hs` |
| 投资日历 | `westock-data calendar YYYY-MM-DD` |
| 新股日历 | `westock-data ipo hs` |
| 热搜 | `westock-data hot stock` |

### 非结构化数据路径
- 互动易（深交所）、上证e互动（上交所）
- 招投标信息（中国政府采购网、地方公共资源交易平台）
- 环评/能评批复（地方生态环境局）
- 项目备案（地方发改委/经信委）
- 专利检索（CNIPA 中国专利公布公告网站）
- 报关数据（海关进出口数据）

---

## 港股市场

### 行情数据
| 数据类型 | 命令/来源 |
|---------|----------|
| 实时行情 | `westock-data quote hk00700` |
| K线 | `westock-data kline hk00700 --period day --limit 20` |
| 分时 | `westock-data minute hk00700` |
| 资金流向 | `westock-data hkfund hk00700` |

### 基本面
| 数据类型 | 命令/来源 |
|---------|----------|
| 公司简况 | `westock-data profile hk00700` |
| 财报多期 | `westock-data finance hk00700 --num 4` |
| 股东结构 | `westock-data shareholder hk00700` |
| 分红 | `westock-data dividend hk00700` |

### 港股特殊关注点
- **配股(Placing)**：HKEX披露易 → "Next Day Disclosure Returns" / "Monthly Return"
- **关联交易(Connected Transaction)**：HKEX公告
- **港股通资格清单**：深交所/上交所官网
- **流动性风险**：日均成交额<500万港币为低流动性
- **货币单位**：所有金额标注 HKD/港元，禁止使用人民币符号
- **业绩预告**：港股无强制要求，注意与A股差异

---

## 美股市场

### 行情数据
| 数据类型 | 命令/来源 |
|---------|----------|
| 实时行情 | `westock-data quote usAAPL`（或 neodata 自然语言查询） |
| K线 | `westock-data kline usAAPL --period day --limit 20` |
| 资金流向 | `westock-data usfund usAAPL`（卖空数据） |

### 基本面
| 数据类型 | 命令/来源 |
|---------|----------|
| 公司简况 | `westock-data profile usAAPL` |
| 财报多期 | `westock-data finance usAAPL --num 4` |

### 美股特殊关注点
- **SEC EDGAR**：10-K（年报）、10-Q（季报）、8-K（重大事件）
- **Earnings Transcript**：Seeking Alpha、Motley Fool
- **内部交易**：SEC Form 4 → OpenInsider.com
- **S-3/ATM**：关注架售注册和按市价发售风险
- **做空数据**：westock-data usfund 查看卖空比例
- **客户集中度**：10-K "Major Customers" 章节
- **货币单位**：所有金额标注 USD/美元

---

## 台湾/日本/韩国市场

### 数据获取方式
- **台湾**：TWSE 基本市况报导网站、Mops 公开资讯观测站、月营收公告
- **日本**：TSE 官网、EDINET 有价证券报告书、公司 IR 页面
- **韩国**：KRX 披露、DART 电子披露系统、月出口数据
- **通用路径**：WebSearch + WebFetch 获取最新信息

### 特殊关注点
- 月度营收/运营数据（可比季度更及时）
- 客户交叉校验（是否为NVDA/TSLA/AAPL供应商）
- 外汇风险（日元/韩元/新台币波动）
- 地缘政治风险（中日/日韩贸易摩擦、台海局势）

---

## 欧洲市场

### 数据获取方式
- **英国**：London Stock Exchange RNS
- **德国**：Deutsche Börse 披露门户
- **法国/北欧**：当地交易所公告
- **通用路径**：WebSearch + WebFetch

### 特殊关注点
- ESG法规披露要求
- 欧盟反补贴/反倾销调查
- 汇率风险（欧元/英镑波动）

---

## Firecrawl 深度爬取指南

Firecrawl MCP 工具是获取非结构化深度信息的利器，特别适用于研报、财报原文、监管文件的获取。

### Firecrawl 工具速查

| 工具 | 适用场景 | 典型用法 |
|------|---------|---------|
| `firecrawl_scrape` | 爬取单个页面内容（财报页、研报页、公司IR页） | `firecrawl_scrape("URL")` |
| `firecrawl_search` | 按关键词搜索财经信息并返回多结果 | `firecrawl_search("AAOI analyst report Q1 2026")` |
| `firecrawl_crawl` | 全站抓取（公司官网、SEC EDGAR某个公司目录） | `firecrawl_crawl("https://ir.company.com")` |
| `firecrawl_extract` | 从多个页面提取结构化数据 | `firecrawl_extract(urls=[...], prompt="提取营收、毛利率")` |
| `firecrawl_map` | 发现网站所有URL | `firecrawl_map("https://investor.nvidia.com")` |
| `firecrawl_agent` | 复杂调研，让AI自行浏览多页面 | `firecrawl_agent("研究光模块产业链瓶颈")` |
| `firecrawl_interact` | 需要点击/翻页的交互页面 | 先scrape获取session，再interact |

### 研究报告获取

```
# 搜索最新研报
firecrawl_search("AAOI 2026 analyst report price target")

# 搜索特定券商研报
firecrawl_search("Citi semiconductor supply chain report 2026")

# 爬取研报全文
firecrawl_scrape("找到的研报URL")

# 多来源结构化对比
firecrawl_extract(urls=[...], prompt="提取各券商对...的目标价、评级、核心论点")
```

### SEC/监管文件获取

```
# 搜索10-K/10-Q
firecrawl_search("AAOI 10-K 2025 filing site:sec.gov")

# 爬取财报全文
found_url = firecrawl_search("AAOI 10-K annual report 2026 sec.gov")
firecrawl_scrape(found_url)

# 发现某公司所有SEC文件
urls = firecrawl_map("https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=...")
for url in urls:
    firecrawl_scrape(url)  # 逐一爬取关键文件
```

### 招投标/项目备案获取

```
# A股招投标
firecrawl_search("XX公司 中标 公告 2026 site:chinabidding.com.cn")

# 环评/能评批复
firecrawl_search("XX公司 年产XX吨 环评批复 2026")

# 地方项目备案
firecrawl_search("XX公司 扩产 项目备案 site:gov.cn")
```

### 深度研究代理模式（推荐用于复杂调研）

```
firecrawl_agent("研究AI光模块产业链，重点关注：
1. 光模块的主要供应商和市场份额
2. InP衬底的供需情况和价格趋势
3. 各家公司的产能扩张计划
4. 客户认证周期和新进入者门槛
请搜索并整理成结构化报告")
```

---

## iwenCai 同花顺问财用法

iwenCai（同花顺问财）适用于快速获取最新财经资讯、板块动态、资金流向。

### 基本用法

```bash
# 通用财经查询
python3 ~/.workbuddy/skills/iwencai-financial-search/scripts/query_iwencai.py \
  --query "搜索关键词"
```

### 典型查询场景

| 场景 | 查询词示例 |
|------|-----------|
| 最新个股新闻 | `"中际旭创 最新新闻"` |
| 板块资金流向 | `"CPO概念 资金流向 今日"` |
| 北向/南向资金 | `"北向资金 今日流入 前十大成交"` |
| 公司公告 | `"天孚通信 最新公告"` |
| 行业动态 | `"光模块行业 最新动态 政策"` |
| 龙虎榜信息 | `"龙虎榜 机构买入 半导体"` |
| 研报摘要 | `"券商对中际旭创最新研报"` |

### 与其他数据源配合

- **先问 iwenCai 获取最新新闻/公告** → 发现有价值线索后
- **再用 neodata 或 westock-data 查结构化数据**（行情、财报细节）
- **最后用 Firecrawl 深爬原文**（研报全文、SEC文件）

---

## 通用搜索策略（所有市场）

### 供应链拆解关键词
| 搜索目标 | 搜索词（英文） | 搜索词（中文） |
|----------|---------------|--------------|
| BOM拆解 | `"[产品]" BOM teardown cost breakdown` | `"[产品]" BOM 拆解 物料清单` |
| 供应商列表 | `"[公司]" supplier list vendors` | `"[公司]" 供应商名单 合作伙伴` |
| 产能证据 | `"[公司]" capacity expansion production line` | `"[公司]" 扩产 产能建设 生产线` |
| 客户证据 | `"[产品]" supply agreement customer order` | `"[产品]" 供货协议 订单 客户认证` |
| 技术壁垒 | `"[技术]" patent landscape moat` | `"[技术]" 专利布局 技术壁垒` |
| 扩产周期 | `"[设备]" lead time delivery cycle bottleneck` | `"[设备]" 交期 扩产周期 产能爬坡` |
