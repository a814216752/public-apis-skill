#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
公共 API 工具集 (Public APIs Tool)
支持检索 480+ 个公共 API，并提供常见免鉴权公共 API 的一键调用功能。
"""

import sys
import io
import json
import urllib.request
import urllib.parse
from pathlib import Path

# 确保在 Windows 控制台环境下输出 UTF-8 中文
if hasattr(sys.stdout, 'buffer'):
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
if hasattr(sys.stderr, 'buffer'):
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

RESOURCE_DIR = Path(__file__).resolve().parent.parent / "resources"
APIS_JSON = RESOURCE_DIR / "apis.json"

def load_apis():
    """加载全部 API 数据"""
    if not APIS_JSON.exists():
        print(f"错误: 未找到 API 数据文件 {APIS_JSON}")
        return {}
    with open(APIS_JSON, "r", encoding="utf-8") as f:
        return json.load(f)

def search_apis(keyword):
    """根据关键词检索 API (匹配分类、名称和描述)"""
    apis_by_cat = load_apis()
    results = []
    kw = keyword.lower()
    
    for cat, apis in apis_by_cat.items():
        for api in apis:
            name = api.get("name", "")
            desc = api.get("description", "")
            url = api.get("url", "")
            status = api.get("status", "")
            
            if kw in cat.lower() or kw in name.lower() or kw in desc.lower():
                results.append({
                    "category": cat,
                    "name": name,
                    "description": desc,
                    "url": url,
                    "status": status
                })
    return results

def list_categories():
    """列出所有 API 分类及数量"""
    apis_by_cat = load_apis()
    print("=== 公共 API 分类汇总 ===")
    for cat, apis in apis_by_cat.items():
        print(f"- {cat} ({len(apis)} 个接口)")

def list_by_category(category_name):
    """列出指定分类下的所有 API"""
    apis_by_cat = load_apis()
    matched = None
    for cat in apis_by_cat:
        if cat.lower() == category_name.lower():
            matched = cat
            break
    if not matched:
        print(f"未找到分类: {category_name}")
        return

    print(f"=== 分类: {matched} ===")
    for api in apis_by_cat[matched]:
        print(f"• 名称: {api.get('name')}")
        print(f"  描述: {api.get('description')}")
        print(f"  地址: {api.get('url')}")
        print(f"  类型: {api.get('status') or '公开'}\n")

def http_get(url, timeout=10):
    """发起 HTTP GET 请求并解析 JSON"""
    try:
        req = urllib.request.Request(
            url,
            headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) PublicAPIs-Agent/1.0"}
        )
        with urllib.request.urlopen(req, timeout=timeout) as response:
            data = response.read().decode("utf-8")
            return json.loads(data)
    except Exception as e:
        return {"error": f"请求失败: {str(e)}"}

# ─── 内置免 Key 热门接口快速调用 ────────────────────────────

def call_exchange_rate(base="cny", target=None):
    """调用汇率接口 (exchange-api)"""
    base = base.lower()
    url = f"https://latest.currency-api.pages.dev/v1/currencies/{base}.min.json"
    data = http_get(url)
    if "error" in data:
        print(data["error"])
        return
    
    date = data.get("date", "未知")
    rates = data.get(base, {})
    
    print(f"=== 汇率查询结果 (基准货币: {base.upper()}, 更新日期: {date}) ===")
    if target:
        target = target.lower()
        val = rates.get(target)
        if val is not None:
            print(f"1 {base.upper()} = {val} {target.upper()}")
        else:
            print(f"未找到目标货币: {target.upper()}")
    else:
        # 显示常见主要货币汇率
        common = ["usd", "eur", "jpy", "gbp", "hkd", "vnd", "krw", "aud", "cad", "cny"]
        for c in common:
            if c != base and c in rates:
                print(f"1 {base.upper()} = {rates[c]} {c.upper()}")

def call_crypto_price(coin="bitcoin"):
    """调用加密货币价格接口 (CoinGecko 免 Key 简易行情)"""
    coin = coin.lower()
    url = f"https://api.coingecko.com/api/v3/simple/price?ids={coin}&vs_currencies=usd,cny"
    data = http_get(url)
    if "error" in data or coin not in data:
        print(f"获取 {coin} 价格失败或名称无效。示例: bitcoin, ethereum, solana, dogecoin")
        return
    
    prices = data[coin]
    print(f"=== 加密货币行情 ({coin.upper()}) ===")
    print(f"美元价格: ${prices.get('usd')}")
    print(f"人民币价格: ¥{prices.get('cny')}")

def call_today_in_history():
    """调用历史上的今天接口 (Today in History)"""
    url = "https://history.muffinlabs.com/date"
    data = http_get(url)
    if "error" in data:
        print(data["error"])
        return
    
    date_str = data.get("date", "")
    events = data.get("data", {}).get("Events", [])[:5]
    print(f"=== 历史上的今天 ({date_str}) ===")
    for idx, ev in enumerate(events, 1):
        year = ev.get("year", "")
        text = ev.get("text", "")
        print(f"{idx}. [{year}年] {text}")

def call_dictionary(word):
    """调用免费词典接口 (Free Dictionary API)"""
    url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{urllib.parse.quote(word)}"
    data = http_get(url)
    if isinstance(data, dict) and "error" in data:
        print(data["error"])
        return
    if isinstance(data, list) and len(data) > 0:
        entry = data[0]
        phonetic = entry.get("phonetic", "")
        print(f"=== 单词查询: {word} {phonetic} ===")
        for m in entry.get("meanings", []):
            pos = m.get("partOfSpeech", "")
            print(f"\n[词性: {pos}]")
            for def_item in m.get("definitions", [])[:3]:
                d = def_item.get("definition", "")
                ex = def_item.get("example", "")
                print(f" • 释义: {d}")
                if ex:
                    print(f"   例句: \"{ex}\"")
    else:
        print(f"未查询到单词 {word} 的释义。")

def call_random_quote():
    """调用随机名言接口 (ZenQuotes)"""
    url = "https://zenquotes.io/api/random"
    data = http_get(url)
    if isinstance(data, list) and len(data) > 0:
        q = data[0]
        print("=== 每日名言 ===")
        print(f"“{q.get('q')}”")
        print(f"—— {q.get('a')}")
    else:
        print("获取名言失败。")

def call_random_cat():
    """调用随机猫咪图片接口 (CATAAS)"""
    print("=== 随机猫咪图片生成 ===")
    print("图片地址: https://cataas.com/cat")
    print("可爱猫咪标签图: https://cataas.com/cat/cute")

def call_qrcode_generate(text):
    """生成二维码接口 (QRServer 免 Key 接口)"""
    encoded = urllib.parse.quote(text)
    qr_url = f"https://api.qrserver.com/v1/create-qr-code/?size=250x250&data={encoded}"
    print(f"=== 二维码已生成 ===")
    print(f"内容: {text}")
    print(f"二维码图片链接: {qr_url}")

def call_ip_lookup(ip=""):
    """调用 IP 归属地查询接口 (ip-api 免 Key)"""
    url = f"http://ip-api.com/json/{ip}" if ip else "http://ip-api.com/json/"
    data = http_get(url)
    if data.get("status") == "success":
        print(f"=== IP 查询结果 ({data.get('query')}) ===")
        print(f"国家/地区: {data.get('country')} ({data.get('countryCode')})")
        print(f"省份/地区: {data.get('regionName')}")
        print(f"城市: {data.get('city')}")
        print(f"经纬度: {data.get('lat')}, {data.get('lon')}")
        print(f"运营商/ISP: {data.get('isp')}")
    else:
        print("IP 查询失败。")

def call_pokemon_info(name):
    """调用宝可梦数据接口 (PokeAPI)"""
    url = f"https://pokeapi.co/api/v2/pokemon/{name.lower()}"
    data = http_get(url)
    if "error" in data or "name" not in data:
        print(f"未找到宝可梦: {name}")
        return
    print(f"=== 宝可梦数据: {data.get('name').title()} (ID: #{data.get('id')}) ===")
    print(f"身高: {data.get('height') / 10} m | 体重: {data.get('weight') / 10} kg")
    types = [t["type"]["name"] for t in data.get("types", [])]
    print(f"属性: {', '.join(types)}")
    abilities = [a["ability"]["name"] for a in data.get("abilities", [])]
    print(f"特性: {', '.join(abilities)}")
    sprite = data.get("sprites", {}).get("front_default", "")
    if sprite:
        print(f"形象图片: {sprite}")

# ─── 命令行入口 ───────────────────────────────────────────────

def main():
    if len(sys.argv) < 2:
        print("使用方式:")
        print("  python api_tool.py search <关键词>         - 检索 480+ 个公共 API")
        print("  python api_tool.py categories             - 列出全部 59 个分类")
        print("  python api_tool.py list <分类名>           - 查看指定分类下的所有 API")
        print("  python api_tool.py fx [基准币] [目标币]     - 查询汇率 (例: fx cny usd)")
        print("  python api_tool.py crypto [币种]          - 查询加密货币价格 (例: crypto bitcoin)")
        print("  python api_tool.py history                - 查询历史上的今天")
        print("  python api_tool.py dict <单词>            - 查询英语单词释义")
        print("  python api_tool.py quote                  - 获取随机名言")
        print("  python api_tool.py cat                    - 获取随机猫咪图片")
        print("  python api_tool.py qr <文本内容>          - 生成二维码图片链接")
        print("  python api_tool.py ip [IP地址]            - 查询 IP 归属地信息")
        print("  python api_tool.py poke <宝可梦名>        - 查询宝可梦资料")
        return

    cmd = sys.argv[1].lower()

    if cmd == "search":
        if len(sys.argv) < 3:
            print("请输入检索关键词，如: python api_tool.py search weather")
            return
        kw = sys.argv[2]
        results = search_apis(kw)
        print(f"=== 搜索关键词: '{kw}' (找到 {len(results)} 个匹配接口) ===")
        for r in results[:20]:
            print(f"• [{r['category']}] {r['name']}")
            print(f"  说明: {r['description']}")
            print(f"  链接: {r['url']}\n")
        if len(results) > 20:
            print(f"... 还有 {len(results) - 20} 个匹配结果未展示。")

    elif cmd in ("categories", "cats"):
        list_categories()

    elif cmd == "list":
        if len(sys.argv) < 3:
            print("请输入分类名，如: python api_tool.py list Weather")
            return
        list_by_category(sys.argv[2])

    elif cmd in ("fx", "exchange", "rate"):
        base = sys.argv[2] if len(sys.argv) > 2 else "cny"
        target = sys.argv[3] if len(sys.argv) > 3 else None
        call_exchange_rate(base, target)

    elif cmd in ("crypto", "btc", "coin"):
        coin = sys.argv[2] if len(sys.argv) > 2 else "bitcoin"
        call_crypto_price(coin)

    elif cmd in ("history", "today"):
        call_today_in_history()

    elif cmd in ("dict", "word", "define"):
        if len(sys.argv) < 3:
            print("请输入要查询的单词，如: python api_tool.py dict hello")
            return
        call_dictionary(sys.argv[2])

    elif cmd in ("quote", "zen"):
        call_random_quote()

    elif cmd == "cat":
        call_random_cat()

    elif cmd in ("qr", "qrcode"):
        if len(sys.argv) < 3:
            print("请输入要生成二维码的文本或链接，如: python api_tool.py qr https://example.com")
            return
        call_qrcode_generate(" ".join(sys.argv[2:]))

    elif cmd == "ip":
        ip_addr = sys.argv[2] if len(sys.argv) > 2 else ""
        call_ip_lookup(ip_addr)

    elif cmd in ("poke", "pokemon"):
        if len(sys.argv) < 3:
            print("请输入宝可梦名称（英文），如: python api_tool.py poke pikachu")
            return
        call_pokemon_info(sys.argv[2])

    else:
        print(f"未知命令: {cmd}，运行不带参数查看帮助。")

if __name__ == "__main__":
    main()
