# memory.py
import asyncio
import math
import os
import logging
import warnings
import re
import json
import threading
from quota import calculate_cost, deduct_balance, get_user_balance

# ==========================================
# 屏蔽各种烦人的底层框架警告
# ==========================================
os.environ["TOKENIZERS_PARALLELISM"] = "false" 
logging.getLogger("transformers").setLevel(logging.ERROR) 
warnings.filterwarnings("ignore") 

# 统一使用 OpenAI 兼容客户端调用 Grok
from openai import AsyncOpenAI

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

grok_client = AsyncOpenAI(
    api_key=api_key,
    base_url="https://api.x.ai/v1"
)

# ==========================================
# 初始化本地离线 Embedding 模型
# ==========================================
print("[系统后台] 正在唤醒潜意识引擎...")

try:
    from sentence_transformers import SentenceTransformer
    current_dir = os.path.dirname(os.path.abspath(__file__))
    local_model_path = os.path.join(current_dir, 'local_model_weights')

    try:
        if not os.path.exists(local_model_path):
            raise FileNotFoundError(local_model_path)
        embed_model = SentenceTransformer(local_model_path)
    except Exception as e:
        print(f"[系统后台] 本地模型不可用，正在从云端获取... ({e})")
        embed_model = SentenceTransformer('shibing624/text2vec-base-chinese')
    print("[系统后台] 潜意识引擎加载就绪！")
except ImportError:
    print("[致命错误] 缺少 sentence_transformers 库")
    embed_model = None
except Exception as e:
    print(f"[警告] 潜意识引擎加载失败：{e}")
    embed_model = None

def cosine_similarity(v1, v2):
    dot_product = sum(a * b for a, b in zip(v1, v2))
    magnitude1 = math.sqrt(sum(a * a for a in v1))
    magnitude2 = math.sqrt(sum(b * b for b in v2))
    if magnitude1 == 0 or magnitude2 == 0: return 0.0
    return dot_product / (magnitude1 * magnitude2)

async def _process_memory(player_text, reply, topic_name, details, day, state):
    """异步处理记忆：总结对话 -> 生成向量 -> 入库"""
    if embed_model is None: return
    
    energy_change = details.get("energy_change", 0)
    healing_gained = details.get("healing_gained", 0)
    score = (abs(energy_change) / 15.0) * 0.4 + (healing_gained / 50.0) * 0.6
    importance = max(0.1, min(1.0, score)) 
    
    if state.current_tier == 1:
        role_desc = "在地下私影店打工、满心生存与负债恐慌的女孩'淼淼'"
        target_noun = "小哥哥"
    elif state.current_tier == 2:
        if getattr(state, "location", "cinema") == "hospital":
            role_desc = "因病住院、无力支付医药费、对眼前男人既依恋又愧疚自责的女孩'淼淼'"
        else:
            role_desc = "仍在私影店、极度依恋眼前这个男人、但深陷记忆断层与分离焦虑的女孩'淼淼'"
        target_noun = "亲爱的"
    elif getattr(state, "location", "cinema") == "hospital":
        role_desc = "已与哥哥相认、在病房休养好转、盼望出院与同居的妹妹"
        target_noun = "哥哥"
    elif getattr(state, "has_seen_past_life", False):
        role_desc = "已想起神族前世、终局之战与惨败记忆的妹妹"
        target_noun = "哥哥"
    elif getattr(state, "doomsday_active", False):
        role_desc = "与哥哥同住但已被宿命与大敌阴影笼罩、恐惧与依赖交织的妹妹"
        target_noun = "哥哥"
    else:
        role_desc = "出院后与哥哥同住温馨公寓、失而复得后幸福依恋的妹妹"
        target_noun = "哥哥"
    
    prompt = f"请以{role_desc}第一人称总结对话为简短记忆(40字内)，格式：【{target_noun}做了什么】+【我的反应】：\n{target_noun}: {player_text}\n你: {reply}"

    try:
        response = await grok_client.chat.completions.create(
            model=model_name,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3
        )
        
        usage = response.usage
        if usage:
            cost = calculate_cost(usage.prompt_tokens, usage.completion_tokens)
            try:
                deduct_balance(state.user_id, cost)
            except ValueError: return 
            
        summary = response.choices[0].message.content.strip()
        
        # 异步化向量生成
        loop = asyncio.get_event_loop()
        embedding = await loop.run_in_executor(None, embed_model.encode, summary)
        
        memory_obj = {
            "summary": summary,
            "embedding": embedding.tolist(),
            "importance": importance,
            "day": day
        }
        
        if topic_name not in state.today_buffer:
            state.today_buffer[topic_name] = []
        state.today_buffer[topic_name].append(memory_obj)

        match = re.search(r'(【.*?】)', summary)
        display_summary = match.group(1) if match else summary.split('+')[0].strip()
        log_msg = f"[{state.current_tier}层记忆] {display_summary} (重要性: {importance:.2f})"
        
        if hasattr(state, 'unseen_memories'):
            state.unseen_memories.append(log_msg)
            state.save_to_db()
        print(f"\n[异步记忆已存入] {log_msg}")
        
    except Exception as e:
        print(f"[异步记忆报错] {e}")

def _run_coro_in_background(coro):
    """在线程中执行协程，避免依赖当前线程事件循环。"""
    def runner():
        try:
            asyncio.run(coro)
        except Exception as e:
            print(f"[后台协程报错] {e}")
    threading.Thread(target=runner, daemon=True).start()

def add_memory_async(player_text, reply, topic_name, details, day, state):
    """供 server.py 背景任务调用"""
    _run_coro_in_background(_process_memory(player_text, reply, topic_name, details, day, state))

def retrieve_memories(player_text, topic_name, state, top_k=3):
    """检索相关记忆 (保持同步，因为调用处在 LLM 生成流程中)"""
    if embed_model is None or topic_name not in state.active_memories: return ""
    
    try:
        query_embedding = embed_model.encode(player_text).tolist()
        scored_memories = []
        for mem in state.active_memories[topic_name]:
            sim = cosine_similarity(query_embedding, mem["embedding"])
            final_score = sim * 0.7 + mem["importance"] * 0.3
            scored_memories.append((final_score, mem))
        
        scored_memories.sort(key=lambda x: x[0], reverse=True)
        top_memories = [item[1] for item in scored_memories[:top_k]]
        
        if not top_memories: return ""
        res = "【脑海中的记忆碎片】\n"
        for m in top_memories: res += f"- {m['summary']}\n"
        return res
    except Exception as e:
        print(f"[检索报错] {e}"); return ""

async def _generate_nightly_buff_async(chat_history_list, user_id):
    """异步生成夜间 Buff"""
    if not chat_history_list: return
    
    # 为了安全，等待清晨结算完成
    await asyncio.sleep(3)
    
    history_str = "\n".join([f"玩家: {h['user']}\n女孩: {h['miaomiao']}" for h in chat_history_list])
    prompt = f"分析以下对话内容，判断是否产生共鸣并赋予四维属性 Buff (JSON 格式):\n{history_str}"
    
    try:
        response = await grok_client.chat.completions.create(
            model=model_name,
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"}
        )
        data = json.loads(response.choices[0].message.content)
        if not data.get("has_buff"): return
        
        # 数据库写入 (使用异步包装 supabase)
        from supabase_config import SUPABASE_URL, SUPABASE_KEY
        from supabase import create_client
        supa = create_client(SUPABASE_URL, SUPABASE_KEY)
        
        res = supa.table("users").select("game_state").eq("id", user_id).execute()
        if not res.data: return
        
        state_dict = res.data[0].get("game_state") or {}
        stat = data.get("stat", "health")
        state_dict.setdefault("buffs", {})[stat] = {
            "name": data.get("name", "夜语温存"),
            "value": int(data.get("value", 2)),
            "duration": 1
        }
        
        # 更新锚点
        state_dict.setdefault("checkpoint", {})["buffs"] = state_dict["buffs"]
        
        supa.table("users").update({"game_state": state_dict}).eq("id", user_id).execute()
        print(f"[异步Buff成功] 用户 {user_id} 获得 {stat} 加成")
    except Exception as e:
        print(f"[异步Buff报错] {e}")

def generate_nightly_buff_async(chat_history_list, user_id):
    """供 server.py 背景任务调用"""
    _run_coro_in_background(_generate_nightly_buff_async(chat_history_list, user_id))
