# Yahoo Finance API

[English](#english) · [中文](#中文)

## English

This repo reads public Yahoo Finance data with Python or curl. You can look up a ticker's quote and fundamentals, price history, financial statements, news, and analyst ratings. You need one EveryInfra API key. You do not need a Yahoo account or cookie. The same API also works as an MCP tool in Claude and Cursor. Billing is per call: these 5 capabilities cost $1.39 per 1,000 calls (about $0.0014 per call). Failed calls and empty results are not charged. The EveryInfra Yahoo Finance API has 10 capabilities, all listed on the platform page: <https://everyinfra.com/en/yahoo-finance-api?utm_source=github&utm_medium=example_repo&utm_campaign=yahoo-finance-api&utm_content=en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/yahoo-finance-api.git
cd yahoo-finance-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py quote AAPL
python main.py history AAPL --out history.csv
python main.py financials AAPL --out financials.json
python main.py news AAPL --out news.csv
python main.py analyst AAPL
```

- Every command takes a ticker (for example AAPL), not a company name. Keep the market suffix if the ticker has one.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=yahoo-finance-api&utm_content=en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"yahoo_finance","action":"search","params":{"keyword":"AAPL"}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `history`, `financials`, `news`, and `analyst` are in [examples/curl.sh](examples/curl.sh).

### Claude and Cursor (MCP)

The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. EveryInfra runs the server, so you install no local program.

Claude Code:

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor and other clients that read `mcp.json` ([examples/mcp.json](examples/mcp.json)):

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Custom connectors in Claude on the web and desktop, and ChatGPT, accept only a URL. Enter <https://api.everyinfra.com/mcp/all>, sign in to EveryInfra when asked, and allow access. You do not need to enter a key. Full steps: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=yahoo-finance-api&utm_content=en_mcp>

### Price

| `action` | Per 1,000 calls |
|---|---|
| `search` | $1.39 |
| `history` | $1.39 |
| `financials` | $1.39 |
| `news` | $1.39 |
| `analyst` | $1.39 |

- Billing is per call, about $0.0014 each. Failed calls, empty results, parameter errors, and authentication failures are not charged.
- A new account gets a $1 trial allowance, valid for 24 hours. No credit card is needed. How to claim it: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=yahoo-finance-api&utm_content=en_pricing>
- Prices for the other 5 Yahoo Finance capabilities are on the platform page: <https://everyinfra.com/en/yahoo-finance-api?utm_source=github&utm_medium=example_repo&utm_campaign=yahoo-finance-api&utm_content=en_pricing>

### Fields

These are the fields that the 5 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `search` (keyword search)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `name` | Name of the object itself, for account, product and business capabilities. |
| `symbol` | Ticker symbol. |
| `sector` | Sector. |
| `industry` | Industry. |
| `market_cap` | Market capitalization. |
| `price` | Price as a number without a currency symbol; see currency. |
| `quote_type` | Instrument type (stock, ETF, index, cryptocurrency, and so on). |
| `pe_ratio` | Price-to-earnings ratio. |
| `dividend_yield` | Dividend yield. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/yahoo-finance-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=yahoo-finance-api&utm_content=en_fields_search>

#### `history` (historical prices)

| Field | Meaning |
|---|---|
| `symbol` | Ticker symbol. |
| `date` | Date of this data row. |
| `open` | Opening price. |
| `high` | High price. |
| `low` | Low price. |
| `close` | Closing price. |
| `volume` | Trading volume. |
| `stock_splits` | Stock split records. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `dividends` | Dividend records. |

All parameters and fields: <https://everyinfra.com/en/yahoo-finance-api/history?utm_source=github&utm_medium=example_repo&utm_campaign=yahoo-finance-api&utm_content=en_fields_history>

#### `financials` (financial statements)

| Field | Meaning |
|---|---|
| `symbol` | Ticker symbol. |
| `income` | Income statement. |
| `balance_sheet` | Balance sheet. |
| `cash_flow` | Cash flow statement. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/yahoo-finance-api/financials?utm_source=github&utm_medium=example_repo&utm_campaign=yahoo-finance-api&utm_content=en_fields_financials>

#### `news` (news)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `url` | Link to the record on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `symbol` | Ticker symbol. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/yahoo-finance-api/news?utm_source=github&utm_medium=example_repo&utm_campaign=yahoo-finance-api&utm_content=en_fields_news>

#### `analyst` (analyst ratings)

| Field | Meaning |
|---|---|
| `symbol` | Ticker symbol. |
| `recommendation_trend` | How the distribution of analyst ratings changes over time. |
| `upgrades_downgrades` | History of rating changes. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/yahoo-finance-api/analyst?utm_source=github&utm_medium=example_repo&utm_campaign=yahoo-finance-api&utm_content=en_fields_analyst>

### FAQ

**Do I need a Yahoo account or cookie to call the API?**

No. Send the `Authorization: Bearer` header with your API key. The request body holds `platform`, `action`, and the capability parameters. You do not scan a QR code, keep a login session, or open a browser.

**How much does it cost? Are failed calls charged? Is there a free allowance?**

Billing is per call, from $1.39 per 1,000 calls. Failed calls, empty results, parameter errors, and authentication failures are not charged. A new account gets a $1 trial allowance, valid for 24 hours. No credit card is needed. How to claim it: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=yahoo-finance-api&utm_content=en_faq>

**Can I connect the Yahoo Finance API to Claude or Cursor?**

Yes. The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. You install no local program. Setup for Claude, Cursor, ChatGPT, and Claude Code: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=yahoo-finance-api&utm_content=en_faq>.

**What legal points apply when I use Yahoo Finance data?**

The EveryInfra Terms of Service require you to make sure your use of the data follows applicable law and the terms of the relevant platform. Do not use the data for anything illegal or anything that violates privacy or intellectual property rights. Do not use bulk scraping for harassment, fraud, or other abuse. When you use personal information such as nicknames and avatars, keep only the fields your business needs.

**Which Yahoo Finance data can I get?**

The EveryInfra Yahoo Finance API has 10 capabilities:

- keyword search
- historical prices
- financial statements
- news
- analyst ratings
- options chains
- trending list
- Earnings and EPS
- key statistics
- institutional holdings

Parameters and return fields for each capability are on the platform page: <https://everyinfra.com/en/yahoo-finance-api?utm_source=github&utm_medium=example_repo&utm_campaign=yahoo-finance-api&utm_content=en_faq>

### Tested

Before release, we ran the 5 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py quote AAPL` | 2026-11-29 18:48 | 1 | $0.001389 |
| `python main.py history AAPL --out history.csv` | 2026-11-29 18:48 | 22 | $0.001389 |
| `python main.py financials AAPL --out financials.json` | 2026-11-29 18:49 | 1 | $0.001389 |
| `python main.py news AAPL --out news.csv` | 2026-11-29 18:49 | 10 | $0.001389 |
| `python main.py analyst AAPL` | 2026-11-29 18:49 | 1 | $0.001389 |

## 中文

本仓库用 Python 或 curl 读 Yahoo Finance 公开数据：按代码查股票报价和基本面、历史行情、财务报表、个股新闻和分析师评级。只需一把 EveryInfra API Key，不用 Yahoo 账号和 Cookie，也能作为 MCP 工具接进 Claude、Cursor。按调用次数计费，这 5 个能力每千次 $1.39（每次约 $0.0014），失败和空结果不收费。Yahoo Finance 共 10 个能力：<https://everyinfra.com/yahoo-finance-api?utm_source=github&utm_medium=example_repo&utm_campaign=yahoo-finance-api&utm_content=zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/yahoo-finance-api.git
cd yahoo-finance-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py quote AAPL
python main.py history AAPL --out history.csv
python main.py financials AAPL --out financials.json
python main.py news AAPL --out news.csv
python main.py analyst AAPL
```

- 所有命令都传标的代码（如 AAPL），不收公司名；带市场后缀的代码要保留后缀。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=yahoo-finance-api&utm_content=zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"yahoo_finance","action":"search","params":{"keyword":"AAPL"}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`history`、`financials`、`news`、`analyst` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 接进 Claude、Cursor（MCP）

远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key；服务器由 EveryInfra 运行，不用装本地程序。

Claude Code：

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor 等读 `mcp.json` 的客户端（[examples/mcp.json](examples/mcp.json)）：

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Claude 网页版和桌面版的自定义连接器、ChatGPT 只能填网址：填 <https://api.everyinfra.com/mcp/all>，连接时登录 EveryInfra 并允许，不用填 Key。完整步骤见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=yahoo-finance-api&utm_content=zh_mcp>

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $1.39 |
| 历史行情 | `history` | $1.39 |
| 财务指标 | `financials` | $1.39 |
| 财经新闻 | `news` | $1.39 |
| 分析师评级 | `analyst` | $1.39 |

- 按调用次数计费，每次约 $0.0014；失败、空结果、参数错误和鉴权失败都不收费。
- 新账号有 $1 试用额度，24 小时内有效，不用信用卡，领取方式见 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=yahoo-finance-api&utm_content=zh_pricing>
- Yahoo Finance 其他 5 个能力的单价见平台页 <https://everyinfra.com/yahoo-finance-api?utm_source=github&utm_medium=example_repo&utm_campaign=yahoo-finance-api&utm_content=zh_pricing>

### 返回字段

下面是这 5 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `search`（关键词搜索）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `name` | 名称。 |
| `symbol` | 股票代码。 |
| `sector` | 所属板块。 |
| `industry` | 所属行业。 |
| `market_cap` | 市值。 |
| `price` | 价格数值，不含货币符号；币种见 currency。 |
| `quote_type` | 标的类型（股票 / ETF / 指数 / 加密货币等）。 |
| `pe_ratio` | 市盈率。 |
| `dividend_yield` | 股息率。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/yahoo-finance-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=yahoo-finance-api&utm_content=zh_fields_search>

#### `history`（历史行情）

| 字段 | 含义 |
|---|---|
| `symbol` | 股票代码。 |
| `date` | 该条数据的日期。 |
| `open` | 开盘价。 |
| `high` | 最高价。 |
| `low` | 最低价。 |
| `close` | 收盘价。 |
| `volume` | 成交量。 |
| `stock_splits` | 拆股记录。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `dividends` | 分红记录。 |

完整参数和字段：<https://everyinfra.com/yahoo-finance-api/history?utm_source=github&utm_medium=example_repo&utm_campaign=yahoo-finance-api&utm_content=zh_fields_history>

#### `financials`（财务指标）

| 字段 | 含义 |
|---|---|
| `symbol` | 股票代码。 |
| `income` | 利润表。 |
| `balance_sheet` | 资产负债表。 |
| `cash_flow` | 现金流量表。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/yahoo-finance-api/financials?utm_source=github&utm_medium=example_repo&utm_campaign=yahoo-finance-api&utm_content=zh_fields_financials>

#### `news`（财经新闻）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `title` | 标题。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `symbol` | 股票代码。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/yahoo-finance-api/news?utm_source=github&utm_medium=example_repo&utm_campaign=yahoo-finance-api&utm_content=zh_fields_news>

#### `analyst`（分析师评级）

| 字段 | 含义 |
|---|---|
| `symbol` | 股票代码。 |
| `recommendation_trend` | 分析师评级分布随时间的变化。 |
| `upgrades_downgrades` | 评级调整历史。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/yahoo-finance-api/analyst?utm_source=github&utm_medium=example_repo&utm_campaign=yahoo-finance-api&utm_content=zh_fields_analyst>

### 常见问题

**调用时要不要提供 Yahoo 账号或 Cookie？**

不用，请求头带 `Authorization: Bearer` 和 API Key 就能调，请求体写 `platform`、`action` 和能力参数。不用扫码、维护登录状态，也不用开浏览器。

**怎么收费？失败了收不收钱？有免费额度吗？**

按调用次数计费，每千次 $1.39 起。失败、空结果、参数错误和鉴权失败都不收费。新账号有 $1 试用额度，24 小时内有效，不用信用卡，领取方式见定价页 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=yahoo-finance-api&utm_content=zh_faq>

**能把 Yahoo Finance 接口接进 Claude、Cursor 吗？**

能，远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key，不用装本地程序。Claude、Cursor、ChatGPT、Claude Code 配置见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=yahoo-finance-api&utm_content=zh_faq>。

**用 Yahoo Finance 数据要注意哪些合规问题？**

EveryInfra 服务条款要求你自行确保数据用法符合适用法律和相关平台条款，禁止用于违法、侵犯隐私或知识产权，或批量抓取用于骚扰、欺诈等恶意用途。用到昵称、头像等个人信息时，只留业务用得上的字段。

**可以拿到 Yahoo Finance 的哪些数据？**

Yahoo Finance 有 10 个能力：关键词搜索、历史行情、财务指标、财经新闻、分析师评级、期权链、热榜、财报与每股收益、统计指标、机构持仓。每个能力的参数和返回字段见平台页 <https://everyinfra.com/yahoo-finance-api?utm_source=github&utm_medium=example_repo&utm_campaign=yahoo-finance-api&utm_content=zh_faq>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 5 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py quote AAPL` | 2026-11-29 18:48 | 1 | $0.001389 |
| `python main.py history AAPL --out history.csv` | 2026-11-29 18:48 | 22 | $0.001389 |
| `python main.py financials AAPL --out financials.json` | 2026-11-29 18:49 | 1 | $0.001389 |
| `python main.py news AAPL --out news.csv` | 2026-11-29 18:49 | 10 | $0.001389 |
| `python main.py analyst AAPL` | 2026-11-29 18:49 | 1 | $0.001389 |

`search` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "id": "AAPL",
  "price": 358.54
}
```

## Updates

One data API test like the ones above, every day on Telegram: [t.me/everyinfra](https://t.me/everyinfra)

每天一条数据接口实测，发在 Telegram 频道：[t.me/everyinfra](https://t.me/everyinfra)

<!-- company-info -->
## Company

EveryInfra LLC · 30 N Gould St, Ste N, Sheridan, WY 82801, USA · +1 (307) 418-3419 · [everyinfra.com](https://everyinfra.com)
<!-- /company-info -->

## License

MIT
