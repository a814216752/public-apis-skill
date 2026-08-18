<div align="center">

# 🌐 Public APIs Skill

**面向 AI Agent / CLI 的智能免费公共接口调用技能**

基于 [n0shake/Public-APIs](https://github.com/n0shake/Public-APIs) 深度整理，支持使用**自然语言**智能检索并直接调用 **59+ 个分类、480+ 个公开 API**。

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=flat-square)](./LICENSE)
[![CI Tests](https://github.com/a814216752/public-apis-skill/actions/workflows/ci.yml/badge.svg)](https://github.com/a814216752/public-apis-skill/actions/workflows/ci.yml)
[![Skills Standard](https://img.shields.io/badge/Agent_Skills-Compatible-success?style=flat-square)](https://skills.sh)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue?style=flat-square&logo=python)](https://python.org)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](https://github.com/a814216752/public-apis-skill/pulls)

</div>

---

## ✨ 核心特性

- 🗣️ **自然语言驱动**：无需记忆复杂的 API 域名与参数，直接用自然语言（例如“*查一下人民币兑美元汇率*”、“*查一下比特币价格*”）触发调用。
- ⚡ **零配置免鉴权**：内置数十种免 API Key 的常用热门服务（汇率、加密货币、天气、历史上的今天、词典、名言、二维码生成等），即装即用。
- 📚 **全量资源检索**：收录 59 大分类、480+ 个公开 API，支持根据需求关键词进行全文模糊搜索，助力开发选型。
- 🔌 **全生态 Agent 兼容**：完美兼容 Claude Code、Codex、Gemini CLI、Antigravity 以及标准 Agent Skills 规范。

---

## 🚀 快速安装

### 方式一：使用 `skills` CLI 一键安装（推荐）

```bash
npx skills@latest add a814216752/public-apis-skill
```

### 方式二：手动克隆至本地技能目录

#### 1. 通用 Agent / Codex
```powershell
git clone https://github.com/a814216752/public-apis-skill.git ~/.agents/skills/public-apis
```

#### 2. Claude Code
```powershell
git clone https://github.com/a814216752/public-apis-skill.git ~/.claude/skills/public-apis
```

---

## 💡 自然语言交互示例

安装后，您可以在任意支持 Agent Skills 的对话终端中直接输入：

| 用户自然语言指令 | 触发接口与说明 | 数据源 |
| :--- | :--- | :--- |
| **“查一下人民币兑美元和越南盾的实时汇率”** | 自动请求并换算最新法定货币汇率 | `currency-api` |
| **“查看比特币和以太坊当前美元价格”** | 获取主流加密货币最新行情数据 | `CoinGecko` |
| **“历史上的今天发生过哪些大事件？”** | 返回当日历史上发生的重大历史事件 | `Today in History` |
| **“查一下单词 serendipity 的释义和例句”** | 返回英文详细释义、词性及例句 | `Free Dictionary API` |
| **“帮我把链接 https://github.com 转成二维码”** | 自动生成高清晰度二维码图片链接 | `QRServer` |
| **“帮我推荐几个免费的天气预测 API”** | 全文检索 480+ 库并列出适合的开源天气接口 | `Public APIs DB` |
| **“查一下 IP 8.8.8.8 的地理归属地”** | 查询 IP 地址所在国家、城市与运营商 | `ip-api` |

---

## 🛠️ 本地命令行工具使用

技能内置了轻量级 Python 脚本，支持在终端独立运行：

```bash
# 1. 关键词全文检索 480+ 个 API
python scripts/api_tool.py search weather

# 2. 查看所有 59 个分类
python scripts/api_tool.py categories

# 3. 查看指定分类下的全部 API
python scripts/api_tool.py list Finance

# 4. 实时汇率查询
python scripts/api_tool.py fx cny usd

# 5. 加密货币行情
python scripts/api_tool.py crypto bitcoin

# 6. 历史上的今天
python scripts/api_tool.py history

# 7. 单词释义查询
python scripts/api_tool.py dict inspiration
```

---

## 📂 项目结构

```text
public-apis-skill/
├── SKILL.md              # Agent 技能核心定义与自然语言规则
├── README.md             # 仓库说明与使用指南
├── LICENSE               # MIT 开源许可证
├── .gitignore            # Git 忽略配置
├── .gitattributes        # 文本换行符规范
├── resources/
│   └── apis.json         # 480+ 公共 API 完整结构化数据库 (59 个分类)
└── scripts/
    └── api_tool.py       # API 检索与免 Key 接口直调工具脚本
```

---

## 📊 收录分类一览 (59 大分类)

<details>
<summary><b>点击展开查看完整 59 个分类列表</b></summary>

- **金融与货币**：Currency (汇率)、Cryptocurrency (加密货币)、Finance (金融财经)
- **开发与云服务**：Analytics (统计分析)、Big Data (大数据)、Authentication (登录鉴权)、Captcha (人机验证)、Cloud Storage (文件存储)、Source Control (代码托管)
- **内容与知识**：Content (综合内容)、Dictionary (词典)、NLP (自然语言处理)、Quotes (名言)、Science (科学)、Math (数学)
- **位置与气象**：Weather (天气预报)、Maps (地图)、Places (地理位置)、Transportation (交通与航空)
- **多媒体与娱乐**：Entertainment (动漫与影视)、Music (音乐与歌词)、Movies (电影)、Videogames (电子游戏)、Placeholder Images (占位图)
- **通信与社交**：Communication (短信与电话)、Social Media (社交媒体)、News (新闻资讯)
- **实用工具**：BarCode / QR Code (二维码/条形码)、URL Shorteners (短链接)、Identity Verification (身份验证)

</details>

---

## 🤝 鸣谢与致谢

- 核心数据源来自于社区维护的优秀项目：[n0shake/Public-APIs](https://github.com/n0shake/Public-APIs)
- 遵循 [Agent Skills](https://skills.sh) 开源标准

---

## 📄 开源许可证

本项目基于 [MIT 许可证](./LICENSE) 开源。
