# -*- coding: utf-8 -*-
"""对齐组统一大作业口径的轻量测试：脱敏与工具目录越权防护（纯标准库，离线可跑）。"""

import os
import tempfile
import unittest

from code_review_agent.redact import redact
from code_review_agent.tools import Tools


class TestRedact(unittest.TestCase):
    def test_redact_common_secrets(self):
        self.assertEqual(redact("key=sk-abcdef123456"), "key=sk-****")
        self.assertNotIn("Bearer abc.token", redact("Authorization: Bearer abc.token"))
        self.assertNotIn("supersecret", redact("api_key = supersecret"))


class TestToolsRedactionAndSafety(unittest.TestCase):
    def test_read_file_redacts_secrets(self):
        with tempfile.TemporaryDirectory() as tmp:
            with open(os.path.join(tmp, "sample.py"), "w", encoding="utf-8") as f:
                f.write('API_KEY = "sk-abcdef123456"\n')
            tools = Tools(tmp)
            out = tools.read_file("sample.py")
            self.assertNotIn("sk-abcdef123456", out)
            self.assertIn("****", out)

    def test_path_traversal_blocked(self):
        with tempfile.TemporaryDirectory() as tmp:
            tools = Tools(tmp)
            with self.assertRaises(PermissionError):
                tools._safe_path("../outside.py")


if __name__ == "__main__":
    unittest.main()
