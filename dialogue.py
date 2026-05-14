# dialogue.py
import os
import json
import time

from openai import OpenAI
from memory import retrieve_memories
from quota import deduct_balance, get_user_balance, calculate_cost  

try:
    import config as app_config
except ImportError:
    app_config = None

api_key = (
    getattr(app_config, "XAI_API_KEY", "")
    or os.environ.get("XAI_API_KEY")
    or os.environ.get("GROK_API_KEY")
    or "missing-api-key"
)
model_name = (
    getattr(app_config, "MODEL_NAME", "")
    or os.environ.get("XAI_MODEL_NAME")
    or "grok-beta"
)

# 初始化 Grok 客户端
grok_client = OpenAI(
    api_key=api_key,
    base_url="https://api.x.ai/v1"
)

# ==========================================
# 辅助函数：按游戏状态解析夜间人设提示词文件
# ==========================================
def resolve_night_persona_filename(state):
    """
    与 server.py 场景/Tier 演进对齐：私影→医院→公寓、Tier3 末日线与前世回忆线。
    """
    tier = getattr(state, "current_tier", 1)
    loc = getattr(state, "location", "cinema")
    if tier == 1:
        return "tier1.txt"
    if tier == 2:
        return "tier2_hospital.txt" if loc == "hospital" else "tier2.txt"
    if tier == 3:
        if loc == "hospital":
            return "tier3_hospital.txt"
        if getattr(state, "has_seen_past_life", False):
            return "tier3_lastwar.txt"
        if getattr(state, "doomsday_active", False):
            return "tier3_doomsday.txt"
        return "tier3_apartment.txt"
    return "tier1.txt"


def load_system_prompt_for_state(state):
    """从 prompts 目录读取与当前状态匹配的人设文件。"""
    current_dir = os.path.dirname(os.path.abspath(__file__))
    filename = resolve_night_persona_filename(state)
    filepath = os.path.join(current_dir, "prompts", filename)
    if not os.path.isfile(filepath):
        # 容错：文件缺失时回退到同 Tier 的默认档
        tier = getattr(state, "current_tier", 1)
        fallback = "tier3_apartment.txt" if tier == 3 else f"tier{tier}.txt"
        filepath = os.path.join(current_dir, "prompts", fallback)
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read().strip()


def narrative_day_anchor_line(state):
    """与存档日轴对齐的叙事锚点（勿与 days_in_tier 混淆）。"""
    d = max(1, int(getattr(state, "day", 1)))
    return f"【叙事锚点】今天是你遇到他的第{d}天。（仅供把握时间感与依恋深浅，不要整句复读，不要每轮都提。）"

# ==========================================
# 核心函数：大模型对话生成 (Single Pass JSON)
# ==========================================
def generate_reply_and_attitude(player_text, state, item_desc=None, topic_name="日常闲聊"):
    """
    拼装完整 Prompt 并调用大模型，一步获取回复和情绪态度。
    """

    # 1. 加载与场景/Tier 分支匹配的基础人设
    base_persona = load_system_prompt_for_state(state)
    day_anchor = f"\n{narrative_day_anchor_line(state)}\n"
    
    # 2. 召回潜意识记忆 (RAG)
    memory_block = retrieve_memories(player_text, topic_name, state, top_k=3)
    if memory_block:
        memory_block = f"\n=========================================\n{memory_block}\n(系统指令：将上述记忆化为你此刻情绪的潜台词，切忌机械复述)\n=========================================\n"
    
    # 3. 拼装短期上下文历史
    context_block = ""
    if hasattr(state, 'today_chat_history') and state.today_chat_history:
        recent_history = state.today_chat_history[-5:] # 取最近 5 轮
        history_str = "\n".join([f"他：“{turn['user']}”\n你：“{turn['miaomiao']}”" for turn in recent_history])
        context_block = f"\n【刚刚的对话回顾（短期记忆）】\n{history_str}\n接着刚刚的对话继续说（【禁止重复】1. 禁止复述：严禁在你的回复开头复述客人刚才说的话（例如禁止说“你说你失恋了呀...”或“你想我想得睡不着吗...”）。2. 禁止回声：严禁机械重复上文对话中的任何台词、感叹词或比喻。3. 拒绝模板：每一回合的括号动作描述（姿态、触碰、力度）必须是全新的，禁止重复上一回合的动作。4. 推进对话：你的回复必须提供“新信息”或“新动作”，而不是原地踏步。）\n"

    # 4. JSON 输出强制指令
    json_instruction = """
    \n【重要系统指令】
    你必须以 JSON 格式输出你的回复。格式必须严格如下：
    {
        "attitude": "happy", // 根据对方的话语或物品，从 "happy" (开心/依赖), "neutral" (中立/平淡), "unhappy" (恐慌/抗拒/难过) 中三选一。
        "reply": "你的直接台词，包含在括号内的动作和神态描写。"
    }
    """

    # 5. 组装玩家的最终输入
    if item_desc:
        final_user_input = f"[系统提示：对方给了你一件物品：{item_desc}]\n他对你说：“{player_text}”"
    else:
        final_user_input = f"他对你说：“{player_text}”"

    passive_wound_str = ""
    if hasattr(state, 'wounds') and state.wounds:
        from wound_data import WOUND_DB
        wound_names = [WOUND_DB[w]['name'] for w in state.wounds if w in WOUND_DB]
        passive_wound_str = f"\n【他现在受伤了：{', '.join(wound_names)}。请在对话中展现出你的心疼或担忧，把他当成一个破碎的、需要被拼凑的人。】\n"

    miaomiao_context = ""
    if getattr(state, "current_tier", 1) == 1 and getattr(state, "location", "cinema") == "cinema":
        exp_logs = getattr(state, "miaomiao_today_experience", []) or []
        exp_text = "；".join(exp_logs[-8:]) if exp_logs else "今天白天没有额外记录。"
        miaomiao_context = (
            f"\n【淼淼当日状态】"
            f"饱食度 {getattr(state, 'miaomiao_hunger', 50)}/{getattr(state, 'miaomiao_max_hunger', 50)}；"
            f"手头余额 {getattr(state, 'miaomiao_money', 0)} 元；"
            f"剩余负债 {getattr(state, 'miaomiao_debt', 75000)} 元。\n"
            f"【淼淼今天白天经历】{exp_text}\n"
            f"（系统指令：这些经历会影响她的语气、情绪稳定性和安全感，你要自然地带出余波，但不要机械复述清单。）\n"
        )
        
    # 修改 6. 构建 Message 列表：
    system_prompt_full = f"{base_persona}{day_anchor}{memory_block}{passive_wound_str}{miaomiao_context}{context_block}{json_instruction}"
    
    messages = [
        {"role": "system", "content": system_prompt_full},
        {"role": "user", "content": final_user_input}
    ]

    try:
        # 1. 检查余额是否足以支付基础费用（例如防范恶意刷接口）
        current_balance = get_user_balance(state.user_id)
        if current_balance <= 0.001: # 设定一个最低阈值
            return "unhappy", "（系统提示：你的精神链接已断开。余额不足，请前往终端充值后再来找她……）"

        # 2. 调用大模型
        response = grok_client.chat.completions.create(
            model=model_name,
            messages=messages,
            response_format={"type": "json_object"}
        )
        
        # 3. 👇 新增：获取 Token 用量并扣费
        usage = response.usage
        if usage:
            cost = calculate_cost(usage.prompt_tokens, usage.completion_tokens)
            try:
                # 尝试扣除余额
                deduct_balance(state.user_id, cost)
                # 可选：如果你想在终端看到每次聊天的花费
                # print(f"[后台计费] 本次调用花费: ${cost:.6f} (Prompt: {usage.prompt_tokens}, Comp: {usage.completion_tokens})")
            except ValueError as e:
                # 理论上前面拦截过，这里是防并发或极端情况
                return "unhappy", f"（系统提示：{str(e)}）"

        # 4. 解析结果 (保持原有代码)
        result_text = response.choices[0].message.content.strip()
        
        if result_text.startswith("```json"):
            result_text = result_text[7:-3].strip()
        elif result_text.startswith("```"):
            result_text = result_text[3:-3].strip()
        
        result_text = result_text.replace('”}', '"}').replace('”\n}', '"\n}').replace('” \n}', '"\n}')
        data = json.loads(result_text)
        
        attitude = data.get("attitude", "neutral").lower()
        reply = data.get("reply", "（她沉默了……）")
        
        if attitude not in ["happy", "neutral", "unhappy"]:
            attitude = "neutral"
            
        return attitude, reply, False
        
    except json.JSONDecodeError:
        print(f"\n[大模型解析异常] 返回的不是合法 JSON: {result_text}")
        fallback_reply = "（她似乎有些恍惚，目光没有焦点，并没有听清你说了什么……）" if state.current_tier < 3 else "（妹妹呆呆地望着空气，似乎陷入了某种幻觉，对你的话毫无反应……）"
        return "neutral", fallback_reply, True
        
    except Exception as e:
        print(f"\n[大模型连接异常] {e}")
        fallback_reply = "（她陷入了短暂的沉默，红蓝色的灯光打在她疲惫的脸上，似乎走神了。）" if state.current_tier < 3 else "（妹妹呆呆地看着空气，好像没有听见你的话。）"
        return "neutral", fallback_reply, True