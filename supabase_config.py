"""Supabase 连接配置。

这里故意不保存真实 Supabase 密钥。请在 .env 或系统环境变量中配置：
- SUPABASE_URL
- SUPABASE_KEY

如果只是自己本地试玩，SUPABASE_KEY 可以使用项目的 service_role key；
不要把它暴露到前端或提交到公开仓库。
"""

import os
from importlib import import_module

try:
    load_dotenv = import_module("dotenv").load_dotenv
    load_dotenv()
except ImportError:
    pass

SUPABASE_URL = os.getenv("SUPABASE_URL", "")
SUPABASE_KEY = (
    os.getenv("SUPABASE_KEY")
    or os.getenv("SUPABASE_SERVICE_ROLE_KEY")
    or os.getenv("SUPABASE_ANON_KEY")
    or ""
)

if not SUPABASE_URL or not SUPABASE_KEY:
    raise RuntimeError(
        "缺少 Supabase 配置：请设置 SUPABASE_URL 和 SUPABASE_KEY，"
        "或参考 README.md / .env.example。"
    )