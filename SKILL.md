---
name: public-apis
description: 免费公共接口（Public APIs）智能调用技能。根据用户的自然语言意图，自动检索并调用 50+ 个分类下的 480+ 个公开 API（包括汇率、加密货币、天气预报、历史上的今天、英语词典、随机名言、二维码生成、IP查询、宝可梦等），快速完成免鉴权接口调用并返回结构化数据。
---

# 公共 API 智能调用技能 (Public APIs)

本技能基于 [n0shake/Public-APIs](https://github.com/n0shake/Public-APIs) 仓库整理，收录了 **59 个分类、480+ 个公共 API**。通过自然语言交互，Agent 可以快速匹配最合适的开放接口，并直接调用免鉴权（无需 API Key）的公共服务返回结果。

---

## 1. 核心工作流

```mermaid
flowchart TD
    A[用户提出自然语言请求] --> B[意图识别与关键词提取]
    B --> C{是否属于内置免 Key 热门接口?}
    C -- 是 --> D[直接请求预置开放端点]
    C -- 否 --> E[检索 resources/apis.json 库]
    E --> F[展示匹配的 API 列表与官方文档链接]
    D --> G[解析 JSON 响应并格式化输出]
    G --> H[向用户呈现清晰中文结果]
    F --> H
```

---

## 2. 常用免 Key 热门接口快速直调速查表

当用户提出以下自然语言需求时，优先使用对应的免鉴权接口直接发起请求：

| 功能类型 | 自然语言指令示例 | 调用端点 / 协议 | 返回说明 |
| :--- | :--- | :--- | :--- |
| **实时汇率** | “查一下人民币兑美元/越南盾汇率” | `GET https://latest.currency-api.pages.dev/v1/currencies/{base}.min.json` | 包含 150+ 种法币/加密货币兑换比率 |
| **加密货币** | “查一下比特币/以太坊当前价格” | `GET https://api.coingecko.com/api/v3/simple/price?ids={coin}&vs_currencies=usd,cny` | 支持 BTC、ETH、SOL 等实时法币行情 |
| **全球天气** | “查询某个经纬度的实时天气” | `GET https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true` | Open-Meteo 免 Key 全球气象预测 |
| **历史今天** | “历史上的今天发生过什么大事” | `GET https://history.muffinlabs.com/date` | 当日历史事件、名人出生与逝世 |
| **英语词典** | “查一下单词 serendipity 的释义和例句” | `GET https://api.dictionaryapi.dev/api/v2/entries/en/{word}` | 英文释义、词性、音标及例句 |
| **随机名言** | “给我一句每日名言” | `GET https://zenquotes.io/api/random` | 英文经典名言与作者 |
| **生成二维码** | “帮我把这个网址生成一个二维码” | `GET https://api.qrserver.com/v1/create-qr-code/?size=250x250&data={text}` | 动态生成标准二维码图片链接 |
| **IP 归属地** | “查一下这个 IP 地址在哪个城市” | `GET http://ip-api.com/json/{ip}` | 国家、省份、城市、经纬度及 ISP 运营商 |
| **宝可梦资料** | “查一下皮卡丘/喷火龙的属性和技能” | `GET https://pokeapi.co/api/v2/pokemon/{name}` | 宝可梦身高、体重、属性、特性及官方形象图 |
| **随机萌宠** | “给我一张可爱的猫咪图片” | `GET https://cataas.com/cat` | 猫咪高清随机图片 |

---

## 3. 本地辅助工具脚本

本技能内置 Python 实用脚本，位于：[`scripts/api_tool.py`](file:///C:/Users/17313/.agents/skills/public-apis/scripts/api_tool.py)。

### 3.1 常用执行命令

1. **关键词搜索所有 480+ API**：
   ```powershell
   python C:\Users\17313\.agents\skills\public-apis\scripts\api_tool.py search <关键词>
   ```

2. **查看所有分类列表**：
   ```powershell
   python C:\Users\17313\.agents\skills\public-apis\scripts\api_tool.py categories
   ```

3. **查看指定分类下的所有 API**：
   ```powershell
   python C:\Users\17313\.agents\skills\public-apis\scripts\api_tool.py list <分类名称>
   ```

4. **一键查询实时汇率**：
   ```powershell
   # 查询人民币兑美元
   python C:\Users\17313\.agents\skills\public-apis\scripts\api_tool.py fx cny usd
   ```

5. **一键查询加密货币**：
   ```powershell
   # 查询比特币
   python C:\Users\17313\.agents\skills\public-apis\scripts\api_tool.py crypto bitcoin
   ```

6. **一键查询单词**：
   ```powershell
   python C:\Users\17313\.agents\skills\public-apis\scripts\api_tool.py dict inspiration
   ```

---

## 4. API 分类索引大全 (59 大分类)

完整的结构化数据文件存储在：[`resources/apis.json`](file:///C:/Users/17313/.agents/skills/public-apis/resources/apis.json)。

### 4.1 金融与货币 (Finance & Currency)
- **Currency (汇率)**: `Currency-api`, `Frankfurter.app`, `ExchangeRatesAPI.io`, `1Forge`, `Fixer.io`
- **Cryptocurrency (加密货币)**: `CoinGecko`, `CoinMarketCap`, `Coinbase`, `BlockCypher`, `CryptoCompare`, `Coinpaprika`
- **Finance (金融财经)**: `Alpha Vantage`, `Yahoo Finance`, `IEX Cloud`, `Financial Modeling Prep`

### 4.2 开发与基础设施 (Development & Infra)
- **Authentication & Security**: `Google reCAPTCHA`, `Anti-Captcha`, `Auth0`, `Firebase Auth`
- **BarCode / QR Code**: `Google Barcode`, `QR Code Generator API`, `Dynamic QR Code`
- **File Storage**: `Dropbox`, `Box`, `Filestack`, `Cloudinary`
- **URL Shorteners**: `Bitly`, `TinyURL`, `Rebrandly`
- **Source Control**: `GitHub API`, `GitLab API`, `Bitbucket API`

### 4.3 知识、内容与工具 (Knowledge & Content)
- **Dictionary & NLP**: `Free Dictionary API`, `Datamuse`, `Wordnik`, `Words API`, `Wiktionary`
- **Content & Facts**: `Wikipedia API`, `Today in History`, `Random Facts`, `Bible API`
- **Quotes**: `ZenQuotes`, `FavQs`, `Quotes on Design`
- **Science & Math**: `NASA Open APIs`, `Newton API`, `Open Science Data`

### 4.4 地理与气象 (Geo & Weather)
- **Weather (气象)**: `Open-Meteo`, `OpenWeatherMap`, `AccuWeather`, `Weatherbit`
- **Maps & Places (地图与地点)**: `Google Places`, `OpenStreetMap / Nominatim`, `Mapbox`, `Foursquare`
- **Transportation (交通)**: `OpenSky Network`, `FlightAware`, `CityBikes`

### 4.5 娱乐、媒体与社交 (Entertainment & Media)
- **Entertainment**: `Pokéapi`, `Rick and Morty API`, `Cat as a Service (CATAAS)`, `Marvel API`, `Anime MAL/Jikan`
- **Music & Video**: `Spotify Web API`, `SoundCloud`, `Last.fm`, `Genius Lyrics`, `YouTube Data API`
- **Social Media**: `Reddit API`, `Twitter/X API`, `Discord API`, `Telegram Bot API`

---

## 5. 自然语言交互响应规范

当用户向你提出需求时，请按以下步骤响应：

1. **直接调用并展示数据**：若用户需求属于即查型（如汇率、天气、历史上的今天、词典、名言、加密货币等），直接通过 HTTP GET 或运行 `scripts/api_tool.py` 抓取数据并使用格式良好的 Markdown 呈现。
2. **多接口推荐与文档指引**：若用户在寻找特定领域的开发接口（如“有没有推荐的免费图床 API 或地图 API”），使用 `search` 工具检索相关 API 并列出接口名称、功能特性、是否开源及官方文档链接。
3. **语言规范**：所有说明与分析必须使用规范的简体中文。
