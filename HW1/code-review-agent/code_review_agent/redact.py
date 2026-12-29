# -*- coding: utf-8 -*-
"""敏感信息脱敏（对齐组统一大作业「运行日志与产物脱敏」要求）。

对工具输出、落盘报告中的明文凭据做遮蔽，避免 API Key、令牌、口令
随审查产物或上下文留存。脱敏只作用于展示/持久化层，不改动被审查源码。
"""

import re

_PATTERNS = [
    (re.compile(r"(sk-[A-Za-z0-9_\-]{6,})"), "sk-****"),
    (re.compile(r"(Bearer\s+)[A-Za-z0-9._\-]+"), r"\1****"),
    (
        re.compile(
            r"((?:api[_-]?key|token|password|passwd|secret)\s*[:=]\s*)"
            r"['\"]?([^\s'\",;]+)",
            re.IGNORECASE,
        ),
        r"\1****",
    ),
]


def redact(text: str) -> str:
    """遮蔽文本中的明文凭据，返回可安全展示/落盘的文本。"""
    if not text:
        return text
    out = str(text)
    for pattern, repl in _PATTERNS:
        out = pattern.sub(repl, out)
    return out
