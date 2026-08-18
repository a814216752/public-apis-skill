#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import unittest
import json
from pathlib import Path
import sys

# 将 scripts 加入 Python 路径
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import api_tool

class TestPublicApis(unittest.TestCase):
    """测试公共 API 技能库的核心功能"""

    def test_load_apis(self):
        apis = api_tool.load_apis()
        self.assertIsInstance(apis, dict)
        self.assertGreater(len(apis), 50, "分类数量应超过 50 个")

    def test_search_apis(self):
        results = api_tool.search_apis("weather")
        self.assertIsInstance(results, list)
        self.assertGreater(len(results), 0, "应能搜索到天气相关的 API")

    def test_search_crypto(self):
        results = api_tool.search_apis("crypto")
        self.assertIsInstance(results, list)
        self.assertGreater(len(results), 0, "应能搜索到加密货币相关的 API")

if __name__ == "__main__":
    unittest.main()
