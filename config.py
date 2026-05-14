"""本地运行配置。

发布到公开仓库时不要在这里提交真实 API Key。试玩时可以二选一：
1. 推荐：在 .env 或系统环境变量里设置 XAI_API_KEY。
2. 临时本地测试：把下面的空字符串改成你的 xAI/Grok API Key，但不要提交。
"""

import os
from importlib import import_module

try:
    load_dotenv = import_module("dotenv").load_dotenv
    load_dotenv()
except ImportError:
    pass

# 你的 xAI/Grok API Key，例如："xai-..."
XAI_API_KEY = os.getenv("XAI_API_KEY") or os.getenv("GROK_API_KEY") or ""

# 也可以通过环境变量 XAI_MODEL_NAME 覆盖。
MODEL_NAME = os.getenv("XAI_MODEL_NAME", "grok-4.20-0309-non-reasoning")
# 备用："grok-4-1-fast-non-reasoning" / "grok-4.20-0309-non-reasoning" / "grok-4.20-0309-reasoning"