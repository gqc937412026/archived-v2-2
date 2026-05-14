# quota.py
from supabase import create_client
from supabase_config import SUPABASE_URL, SUPABASE_KEY

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

def get_user_balance(user_id):
    data = supabase.table("users").select("balance").eq("id", user_id).execute()
    if data.data:
        return float(data.data[0]["balance"])
    return 0.0

def deduct_balance(user_id, cost_usd):
    current = get_user_balance(user_id)
    if current < cost_usd:
        current_pts = int(current * 10000)
        cost_pts = int(cost_usd * 10000) + 1 # 向上取整保底
        raise ValueError(f"❌ 潜意识积分不足！当前剩余 {current_pts} 积分，本次神经链接需要 {cost_pts} 积分。")
        
    new_balance = current - cost_usd
    supabase.table("users").update({"balance": new_balance}).eq("id", user_id).execute()
    return new_balance

# 新增：精确 token 计费（2026年4月 Grok 最新价格）
def calculate_cost(prompt_tokens: int, completion_tokens: int) -> float:
    """精确计算本次调用花费（美元）"""
    input_price = 0.00000020   # $0.20 / 1M input tokens
    output_price = 0.00000050  # $0.50 / 1M output tokens
    return (prompt_tokens * input_price) + (completion_tokens * output_price)

supa = supabase