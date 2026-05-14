# server.py
import os
import json
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
import dialogue
import memory
from chat_data import CHAT_OPTIONS_TIER_1, CHAT_OPTIONS_TIER_2, CHAT_OPTIONS_TIER_3
try:
    import config
except ImportError:
    config = None

# 引入你的 supabase 客户端
from supabase_config import SUPABASE_URL, SUPABASE_KEY
from supabase import create_client

# 引入你的游戏核心状态与各种数据表
from state import GameState
from job_data import JOB_ROUTES
from event_data import WORK_EVENTS
from promote_event_data import PROMOTE_EVENTS
from unlock_event_data import UNLOCK_EVENTS
from event_item_data import EVENT_ITEM_DB # 👈 新增事件物品库

supa = create_client(SUPABASE_URL, SUPABASE_KEY)
app = FastAPI()

# 挂载静态文件夹
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATIC_DIR = os.path.join(BASE_DIR, "static")
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

# ==========================================
# 定义前端传过来的数据包格式 (严格规定)
# ==========================================
class AuthRequest(BaseModel):
    email: str
    password: str

class GameRequest(BaseModel):
    user_id: str

class StartJobRequest(BaseModel):
    user_id: str
    job_id: str

class ShowWoundRequest(BaseModel):
    user_id: str
    wound_id: str
    user_text: str

class JobStepRequest(BaseModel):
    user_id: str

class ResolveEventRequest(BaseModel):
    user_id: str
    event_id: str
    option_idx: int    # 玩家选了哪个选项 (如果是隐藏选项，传 99)
class BuyRequest(BaseModel):
    user_id: str
    item_idx: int  # 货架上的索引 (0-9)
    shop_type: str = "gift"  # 新增：判断是在哪个商店买的
class ChatRequest(BaseModel):
    user_id: str
    user_text: str

class GiftRequest(BaseModel):
    user_id: str
    item_name: str
    user_text: str

class ShopUnlockRequest(BaseModel):
    user_id: str
    password: str

class MysteryChatRequest(BaseModel):
    user_id: str
    user_text: str

class EndNightRequest(BaseModel):
    user_id: str
    is_passive: bool = False

class UpgradeRequest(BaseModel):
    user_id: str
    stat_name: str

class QuitJobRequest(BaseModel):
    user_id: str

class BuyFoodRequest(BaseModel):
    user_id: str
    food_id: str

class UseFoodRequest(BaseModel):
    user_id: str
    food_id: str

class EatTogetherRequest(BaseModel):
    user_id: str
    food_id: str
    user_text: str
class CombatActionRequest(BaseModel):
    user_id: str
    skill_id: str
class BuyMedicineRequest(BaseModel):
    user_id: str
    med_id: str

class UseMedicineRequest(BaseModel):
    user_id: str
    med_id: str

MED_KEY_ALIASES = {
    "hidden_buff_health_1": "buff_hidden_health_1",
    "hidden_buff_intuition_1": "buff_hidden_intuition_1",
    "hidden_buff_eq_1": "buff_hidden_eq_1",
    "hidden_buff_iq_1": "buff_hidden_iq_1",
    "hidden_buff_energy_1": "buff_hidden_energy_1"
}


def can_unlock_hidden_medicine(state: GameState) -> bool:
    """直觉线达到第五阶（大宗贸易居间人）后，才有资格解锁隐藏药柜。"""
    return state.job_levels.get("intuition", 0) >= 5

def get_any_item(item_key):
    """万能物品读取器：从所有数据库中寻找该物品"""
    from item_data import ITEM_DB
    from food_data import FOOD_DB
    from medicine_data import MEDICINE_DB
    if item_key in ITEM_DB: return ITEM_DB[item_key]
    if item_key in FOOD_DB: return FOOD_DB[item_key]
    canonical_key = MED_KEY_ALIASES.get(item_key, item_key)
    if canonical_key in MEDICINE_DB: return MEDICINE_DB[canonical_key]
    if item_key in EVENT_ITEM_DB: return EVENT_ITEM_DB[item_key] # 👈 确保能读取到事件掉落物品
    return None

def load_prompt_file(filename: str) -> str:
    current_dir = os.path.dirname(os.path.abspath(__file__))
    prompt_path = os.path.join(current_dir, "prompts", filename)
    with open(prompt_path, "r", encoding="utf-8") as f:
        return f.read().strip()

def call_mystery_llm(system_prompt: str, user_prompt: str) -> dict:
    response = dialogue.grok_client.chat.completions.create(
        model=dialogue.model_name,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        response_format={"type": "json_object"}
    )
    raw = response.choices[0].message.content.strip()
    if raw.startswith("```json"):
        raw = raw[7:-3].strip()
    elif raw.startswith("```"):
        raw = raw[3:-3].strip()
    return json.loads(raw)

def settle_miaomiao_private_day(state, event_script):
    """私影阶段女主白天四段式结算：上班、还债、进食、记录当日经历。"""
    import random
    if getattr(state, "location", "cinema") != "cinema" or state.current_tier != 1:
        return
    if getattr(state, "miaomiao_settlement_day", 0) == state.day:
        return

    if not hasattr(state, "miaomiao_today_experience"):
        state.miaomiao_today_experience = []

    state.miaomiao_today_experience = []
    day_logs = state.miaomiao_today_experience

    event_script.append({"text": "【白天回溯】你离开后，淼淼在深渊私影熬过了漫长的一天。"})

    # 1) 上班阶段（5小时）
    work_pool = [
        {"key": "idle", "weight": 554, "money_delta": 0, "healing_delta": 0, "text": "第{hour}小时：前台冷清，没有客人点她的钟。"},
        {"key": "normal", "weight": 296, "money_delta": 250, "healing_delta": 0, "text": "第{hour}小时：来了一位普通客人，她咬牙陪笑做完流程，赚了 250 元。"},
        {"key": "rich", "weight": 80, "money_delta": 500, "healing_delta": 0, "text": "第{hour}小时：来了个出手阔绰的客人，点钟结束后多给了钱，进账 500 元。"},
        {"key": "gross", "weight": 70, "money_delta": -200, "healing_delta": 0, "text": "第{hour}小时：碰上恶心客人提过分要求，她拒绝后被投诉，店里反扣了 200 元。"}
    ]
    total_work_income = 0
    for hour in range(1, 6):
        picked = random.choices(work_pool, weights=[i["weight"] for i in work_pool], k=1)[0]
        before_money = max(0, int(getattr(state, "miaomiao_money", 0)))
        after_money = max(0, before_money + picked["money_delta"])
        real_delta = after_money - before_money
        state.miaomiao_money = after_money
        total_work_income += real_delta
        line = f"🕒 {picked['text'].format(hour=hour)}（余额 {before_money} → {after_money}）"
        event_script.append({"text": line})
        day_logs.append(line)

    event_script.append({"text": f"【上班结算】淼淼今天在店里合计净收入 {total_work_income} 元。", "sysMsg": f"💰 女主收入 +{total_work_income}"})
    day_logs.append(f"上班合计净收入 {total_work_income} 元。")

    # 2) 还债阶段
    repay_plan = 750
    repay_amount = min(repay_plan, max(0, int(getattr(state, "miaomiao_money", 0))))
    state.miaomiao_money = max(0, state.miaomiao_money - repay_amount)
    state.miaomiao_debt = max(0, int(getattr(state, "miaomiao_debt", 75000)) - repay_amount)
    event_script.append({
        "text": f"【还债结算】催收系统自动划扣了 {repay_amount} 元，本日目标 750 元。剩余负债：{state.miaomiao_debt} 元。",
        "sysMsg": f"📉 女主负债 -{repay_amount}"
    })
    day_logs.append(f"还债阶段被划扣 {repay_amount} 元，剩余负债 {state.miaomiao_debt} 元。")

    if repay_amount < 100:
        state.healing_tiers[1] = max(0, state.healing_tiers[1] - 6)
        bad_line = "傍晚，一个伪装成客人的催债人混进店里，当众扇了她一巴掌，贴着耳边咒骂威胁。她整个人都在发抖。"
        event_script.append({"text": bad_line, "sysMsg": "🩹 治愈度 -6"})
        day_logs.append("因还款不足 100 元触发上门催债，被当面侮辱，治愈度大幅下降。")
    elif repay_amount < 500:
        state.healing_tiers[1] = max(0, state.healing_tiers[1] - 2)
        bad_line = "夜里，催债电话一通接一通，污言秽语和威胁几乎把她逼到窒息。"
        event_script.append({"text": bad_line, "sysMsg": "🩹 治愈度 -2"})
        day_logs.append("因还款不足 500 元触发电话催债，治愈度下降。")

    # 3) 购买食物/进食阶段
    hunger_before = max(0, int(getattr(state, "miaomiao_hunger", 50)))
    eat_msg = "她今天几乎没钱吃东西，只能喝水硬扛，胃里空得发疼。"
    hunger_gain = 0
    food_cost = 0
    if state.miaomiao_money >= 80:
        food_cost = 80
        hunger_gain = 40
        eat_msg = "她咬牙买了一份稍微像样的热食，总算吃了顿好的。"
    elif state.miaomiao_money >= 40:
        food_cost = 40
        hunger_gain = 20
        eat_msg = "她只买得起最普通的一餐，勉强垫住了胃。"
    elif state.miaomiao_money > 20:
        food_cost = 20
        hunger_gain = 10
        eat_msg = "她从便利店买了点最便宜的食物，匆匆塞了几口。"

    if food_cost > 0:
        state.miaomiao_money = max(0, state.miaomiao_money - food_cost)
    state.miaomiao_hunger = min(getattr(state, "miaomiao_max_hunger", 50), hunger_before + hunger_gain)
    event_script.append({
        "text": f"【进食阶段】{eat_msg}（饱食度 {hunger_before} → {state.miaomiao_hunger}，余额 {state.miaomiao_money}）",
        "sysMsg": f"🍽️ 女主饱食 +{hunger_gain}" if hunger_gain > 0 else "🍽️ 女主几乎未进食"
    })
    day_logs.append(f"进食阶段：饱食度 {hunger_before}->{state.miaomiao_hunger}，当前余额 {state.miaomiao_money}。")
    state.miaomiao_settlement_day = state.day

def generate_overnight_script(state):
    """统一生成过夜、治愈度衰减、饥饿伤口、致死判定、梦魇、第二天的废土剧本文案"""
    import random
    event_script = []
    
    # 0. 私影阶段女主白天事件（上班→还债→进食）
    settle_miaomiao_private_day(state, event_script)

    # 1. 治愈度衰减文本 (先判定这个，决定淼淼在梦里的状态)
    is_dead = getattr(state, 'is_miaomiao_dead', False)
    visited = getattr(state, 'visited_today', False)
    current_hunger_preview = max(0, int(getattr(state, "miaomiao_hunger", 50)))
    hunger_cost = min(45, current_hunger_preview)
    if hunger_cost == 0:
        hunger_penalty = 4
    elif hunger_cost < 30:
        hunger_penalty = 1
    else:
        hunger_penalty = 0
    hunger_safe = hunger_cost >= 30
    
    if not visited and state.current_tier < 3 and not is_dead:
        consec = getattr(state, 'consecutive_missed_days', 0) + 1
        decay = 2 ** consec
        current_healing = state.healing_tiers[state.current_tier] - decay
        
        if state.current_tier == 1:
            if hunger_safe:
                event_script.append({"text": "当这座城市步入深夜，你的心脏突然传来一阵抽痛。她今天至少没空着肚子熬过去。"})
            else:
                event_script.append({"text": "当这座城市步入深夜，你的心脏突然传来一阵抽痛。你知道她今天不仅等不到你，连肚子都可能没填饱。"})
        else:
            event_script.append({"text": "当这座城市步入深夜，你的心脏突然传来一阵抽痛。"})
        if consec == 1:
            if state.current_tier == 1 and not hunger_safe:
                event_script.append({"text": "那是淼淼在梦中又被心结缠绕的哀鸣。你一整天都没有去看她，她独自咽下的绝望和饥饿一起啃噬着她……"})
            else:
                event_script.append({"text": "那是淼淼在梦中又被心结缠绕的哀鸣。你一整天都没有去看她，她独自咽下的绝望消耗着你们的生命……"})
        else:
            event_script.append({"text": f"⚠️ 警告：你已经连续 {consec} 天没有去见她了！\n被抛弃的恐慌在她的潜意识里疯狂滋生！"})
            
        event_script.append({
            "text": f"💔 淼淼的治愈度流失了 {decay} 点！(剩余: {max(0, current_healing)}/100)", 
            "sysMsg": f"📉 治愈度 -{decay}"
        })
        
        if current_healing <= 0:
            event_script.append({"text": "你感到一阵难以名状的心悸，仿佛某种极其珍贵的东西正在这座城市的某个角落里无声地碎裂……"})
            state.is_miaomiao_dead = True
            state.has_seen_death_event = False # 标记为还没看过震惊过场
            
    elif visited and not is_dead:
        char_name = "妹妹" if state.current_tier == 3 else "淼淼"
        if state.current_tier == 1:
            if hunger_safe:
                event_script.append({"text": f"昨夜你的陪伴抚平了{char_name}的不安。她今天虽然辛苦，但至少没饿着肚子，心结没有恶化。"})
            else:
                event_script.append({"text": f"昨夜你的陪伴抚平了{char_name}的不安，但她白天吃得太差，夜里还是疼得蜷起身子。你听见自己的愧疚在胸口发响。"})
        else:
            event_script.append({"text": f"昨夜你的陪伴抚平了{char_name}的不安。这难得的安全感让她睡了个好觉，心结没有恶化。"})

    # 1.5 女主饱食度跨天扣减反馈（由 new_day 实际扣除，这里做预告文案）
    if state.current_tier == 1 and not is_dead and hunger_cost >= 0:
        if hunger_cost == 0:
            event_script.append({"text": "她胃里空无一物，整晚只能蜷着身体熬到天亮。", "sysMsg": f"🩹 治愈度 -{max(1, hunger_penalty)}"})
        elif 0 < hunger_cost < 30:
            event_script.append({"text": "她只垫了几口，半夜被饿醒了好几次，脸色更苍白了。", "sysMsg": "🩹 治愈度 -1"})
        elif 30 <= hunger_cost <= 45:
            event_script.append({"text": "她有些饿，但还能撑住。至少今晚没被饥饿彻底击垮。"})

    # 2. 饥饿伤口 (紧随其后，在睡梦中发作)
    if getattr(state, 'hunger', 100) <= 0:
        import uuid
        unique_w_id = f"w_health_starve#{uuid.uuid4().hex[:8]}"
        state.wounds[unique_w_id] = 0 # 允许无限叠加！
        
        event_script.append({
            "text": "深夜，胃部传来一阵阵痉挛的绞痛。极度的饥饿像野兽般撕扯着你的胃壁，让你在半梦半醒间感到一阵极度的虚弱与眩晕...", 
            "sysMsg": "💥 受伤【急性代谢代偿】 (S 体魄 -2)"
        })

    # 3. 伤口致死判定 (核心微调：紧挨着饥饿伤口之后)
    # 如果刚加的饥饿伤口成了第10个伤，这里就会立刻截断，触发结局，不再进入后续的梦魇和黎明
    if len(state.wounds) >= 10:
        event_script.extend([
            {"text": "沉睡中，满身的伤口让你的骨髓都在痛...", "bg": "bg_blood_red", "sysMsg": "💀 GAME OVER"},
            {"text": "恍惚间，你好像又看到了那个熟悉的身影对你笑着，你伸出双手想要拥抱她，却被一个影子切断了你和她之间的距离..."},
            {"text": "你拼尽全力发出一声撕心裂肺的吼叫，可无济于事，随即堕入比深渊更深的黑暗，再也没有醒来..."},
            {"text": "游戏结束，达成结局【千疮百孔的灵魂】"}
        ])
        # 直接返回，阻止后续流程
        return {"is_combat": False, "event_script": event_script}

    # 4. 梦魇判定 (熬过了伤口，在彻底入睡前/睡梦中遭遇袭击)
    if random.random() < 0.30 and getattr(state, 'combat_state', None) is None:
        from enemy_data import ENEMIES
        enemy = ENEMIES.get(state.current_tier, ENEMIES[1])
        level_multiplier = 1.0 + (getattr(state, 'level', 1) - 1) * 0.15
        scaled_hp = int(enemy["hp"] * level_multiplier)
        scaled_atk = int(enemy["atk"] * level_multiplier)
        karma = getattr(state, 'karma', 50)
        initial_ap = max(1, min(5, int(karma / 20) + 1))
        initial_hp = max(5, state.energy) 
        
        state.combat_state = {
            "enemy_id": state.current_tier, "enemy_name": enemy["name"],
            "enemy_hp": scaled_hp, "enemy_max_hp": scaled_hp,
            "enemy_atk": scaled_atk, "player_ap": initial_ap,
            "player_hp": initial_hp, "player_max_hp": initial_hp,
            "player_dodge": False, "enemy_stunned": False, "logs": []
        }
        event_script.append({
            "text": f"就在此时，浓雾突然涌入你的意识...\n\n你被拉入了梦魇！遭遇了【{enemy['name']}】！", 
            "sysMsg": "⚠️ 梦魇降临", "bg": "bg_blood_red"
        })
        from skill_data import SKILLS
        skill_list = [dict(id=k, **v) for k, v in SKILLS.items()]
        return {"is_combat": True, "event_script": event_script, "skills": skill_list}

    # 5. 第二天黎明 (如果没死，也没进梦魇 / 或者打赢了梦魇)
    event_script.append({"text": "🌅 新的一天到来了..."})
    
    # 根据女主是否存活，给出截然不同的黎明文案
    if not is_dead:
        event_script.append({"text": f"经过一夜的休息，你勉强恢复了 10 点心力。(当前心力: {min(200, state.energy + 10)}/200)", "sysMsg": "🩸 心力 +10"})
        event_script.append({"text": "你回到无情的都市里，盼望着今天能多为她挣点儿钱..."})
    else:
        event_script.append({"text": "冰冷的白日再度用刀子般的光切开黑夜，你完全不知道未来在何方..."})
        
    return {"is_combat": False, "event_script": event_script}
# ==========================================
# 核心路由与 API 接口
# ==========================================
BASIC_JOBS = {
    "job_health_1": {"name": "重体力搬运", "desc": "在废弃工业区搬运建材。极度消耗体力，但收益稳定。（受【健康】加成）", "stat": "health", "base_money": 40},
    "job_intuition_1": {"name": "黑市拾荒", "desc": "在电子垃圾堆中寻找可用废件。收益全看运气。（受【直觉】加成）", "stat": "intuition", "base_money": 35},
    "job_eq_1": {"name": "街头推销", "desc": "向冷漠的路人推销劣质营养膏。需要看人脸色。（受【情商】加成）", "stat": "eq", "base_money": 45}
}

@app.get("/")
def read_root():
    """玩家访问网址时，直接返回网页界面"""
    return FileResponse(os.path.join(STATIC_DIR, "index.html"))

@app.post("/api/login")
def login(req: AuthRequest):
    try:
        res = supa.auth.sign_in_with_password({"email": req.email, "password": req.password})
        user_id = res.user.id
        
        # 查余额
        data = supa.table("users").select("balance").eq("id", user_id).execute()
        balance = float(data.data[0]["balance"]) if data.data else 0.0
        
        return {
            "success": True, 
            "user_id": user_id, 
            "balance_pts": int(balance * 10000)
        }
    except Exception as e:
        return {"success": False, "error": str(e)}

@app.post("/api/register")
def register(req: AuthRequest):
    try:
        res = supa.auth.sign_up({"email": req.email, "password": req.password})
        user_id = res.user.id
        
        # 写入初始数据
        supa.table("users").insert({
            "id": user_id,
            "email": req.email, 
            "balance": 0.5,
            "game_state": {}       
        }).execute()
        
        return {
            "success": True, 
            "user_id": user_id, 
            "balance_pts": 5000
        }
    except Exception as e:
        return {"success": False, "error": "注册失败，邮箱被占用或密码过短"}

@app.post("/api/new_game")
def new_game(req: GameRequest):
    try:
        print(f"【后端成功接收玩家ID】: {req.user_id}") # 👈 打印收到的真实ID
        
        state = GameState(user_id=req.user_id)
        if state.has_save():
            state.clear_save()
        
        clean_state = GameState(user_id=req.user_id)
        clean_state.save_to_db()
        
        return {"success": True, "state": clean_state.to_dict()}
    except Exception as e:
        import traceback
        traceback.print_exc()
        return {"success": False, "error": str(e)}

@app.post("/api/load_game")
def load_game(req: GameRequest):
    try:
        print(f"【后端成功接收玩家ID】: {req.user_id}") 
        
        state = GameState(user_id=req.user_id)
        if not state.has_save():
            return {"success": False, "error": "未检测到存档记录，请先开启新游戏。"}
            
        # 👇 核心：只要点击读取游戏，直接强行回档到当天的清晨！一切中途进度作废！
        state.restore_checkpoint()
            
        return {"success": True, "state": state.to_dict()}
    except Exception as e:
        import traceback
        traceback.print_exc()
        return {"success": False, "error": str(e)}
    
@app.post("/api/get_jobs")
def get_jobs(req: GameRequest):
    """获取玩家当前各路线处于的特定等级工作"""
    try:
        state = GameState(user_id=req.user_id)
        active_jobs = {}
        
        # 遍历配置表，只把玩家目前已解锁对应等级的那份工作挑出来传给前端
        for route_id, route_data in JOB_ROUTES.items():
            if route_id in state.job_levels:
                lvl = state.job_levels[route_id]
                job_info = route_data["levels"][lvl]
                active_jobs[route_id] = {
                    "route_name": route_data["route_name"],
                    "level": lvl,
                    "name": job_info["name"],
                    "desc": job_info["desc"]
                }
                
        return {"success": True, "jobs": active_jobs}
    except Exception as e:
        return {"success": False, "error": str(e)}

@app.post("/api/start_job")
def start_job(req: StartJobRequest):
    """玩家选择一份工作，准备开始 6 步循环"""
    try:
        state = GameState(user_id=req.user_id)
        
        # 👇 修复：这里改为检查我们独立的 JOB_ROUTES 配置表
        from job_data import JOB_ROUTES
        if req.job_id not in JOB_ROUTES:
            return {"success": False, "error": "未知的工作路线。"}
            
        state.active_job = req.job_id
        state.job_step = 0
        state.save_to_db()
        return {"success": True, "state": state.to_dict()}
    except Exception as e:
        return {"success": False, "error": str(e)}
    
@app.post("/api/upgrade_stat")
def upgrade_stat(req: UpgradeRequest):
    """消耗属性点，提升四维"""
    try:
        state = GameState(user_id=req.user_id)
        if state.stat_points <= 0:
            return {"success": False, "error": "没有可用的属性点。"}
            
        if req.stat_name not in state.stats:
            return {"success": False, "error": "未知的属性类型。"}
            
        # 扣除点数，增加属性
        state.stats[req.stat_name] += 1
        state.stat_points -= 1
        state.save_to_db()
        
        # 提示文案映射
        stat_cn = {"health": "健康", "eq": "情商", "intuition": "直觉", "iq": "智商"}
        msg = f"✨ 升级成功！你的【{stat_cn[req.stat_name]}】提升到了 {state.stats[req.stat_name]}！"
        
        return {"success": True, "message": msg, "state": state.to_dict()}
    except Exception as e:
        return {"success": False, "error": str(e)}

@app.post("/api/do_job_step")
def do_job_step(req: JobStepRequest):
    try:
        import random
        import math
        state = GameState(user_id=req.user_id)
        route_id = state.active_job
        
        if not route_id or state.job_step >= 6:
            return {"success": False, "error": "当前没有正在进行的工作。"}
            
        lvl = state.job_levels[route_id]
        job_info = JOB_ROUTES[route_id]["levels"][lvl]
        eff_stats = state.get_effective_stats()

        # --- 1. 动态事件触发判定 ---
        base_chance = 0.08
        intuition_bonus = max(0, (eff_stats.get("intuition", 10) - 10) * 0.02)
        
        if random.random() < (base_chance + intuition_bonus):
            event_pool = []
            triggered_events = getattr(state, 'triggered_events', [])

            # A. 载入常规事件池，并剔除已触发的
            pool_key = f"{route_id}_{lvl}"
            normal_events = WORK_EVENTS.get(pool_key, [])
            for ev in normal_events:
                if ev["id"] not in triggered_events:
                    event_pool.append(ev)
            
            # B. 判定是否加入升职事件
            if lvl < 5:
                next_lvl_info = JOB_ROUTES[route_id]["levels"].get(lvl + 1)
                if next_lvl_info:
                    req_prof = next_lvl_info.get("req_prof", 99999)
                    req_stats = next_lvl_info.get("req_stats", {})
                    
                    prof_met = state.proficiencies.get(route_id, 0) >= req_prof
                    stats_met = all(eff_stats.get(k, 0) >= v for k, v in req_stats.items())
                    
                    promo_key = f"{route_id}_promo_{lvl}"
                    # 👇 核心修改：加上 promo_key not in triggered_events，错过就不再有！
                    if prof_met and stats_met and promo_key in PROMOTE_EVENTS and promo_key not in triggered_events:
                        event_pool.append(PROMOTE_EVENTS[promo_key])
                        
            # C. 判定是否加入解锁新路线事件
            unlockable_routes = ["iq", "corporate", "hospital", "charity"]
            for u_route in unlockable_routes:
                if u_route not in state.job_levels:
                    req_stats = JOB_ROUTES[u_route]["levels"][1].get("req_stats", {})
                    stats_met = all(eff_stats.get(k, 0) >= v for k, v in req_stats.items())
                    unlock_key = f"unlock_{u_route}"
                    
                    # 👇 核心修改：加上 unlock_key not in triggered_events，机会只有一次！
                    if stats_met and unlock_key in UNLOCK_EVENTS and unlock_key not in triggered_events:
                        event_pool.append(UNLOCK_EVENTS[unlock_key])
                        
            # D. 如果事件池里有东西，直接抽一个拉起遮罩！
            if event_pool:
                picked_event = random.choice(event_pool)
                return {
                    "success": True,
                    "type": "event",
                    "event_data": picked_event,
                    "state": state.to_dict()
                }

        # --- 2. 正常打工结算 (这里保留你原本完善的全部收益/扣除逻辑) ---
        old_hunger = state.hunger
        old_energy = state.energy
        is_exhausted = (old_energy <= 0)
        is_starving = (old_hunger <= 0)

        # 收益计算
        prof = state.proficiencies.get(route_id, 0)
        prof_bonus = int(prof / 40) 
        total_stat_multiplier = 0
        tags = job_info["stat_tags"]
        for tag in tags:
            s_val = eff_stats.get(tag, 0)
            total_stat_multiplier += math.sqrt(max(0, s_val)) / 3.5
        avg_stat_multiplier = total_stat_multiplier / len(tags) if tags else 1.0
        
        base_roll = job_info['base_money'] * random.uniform(0.9, 1.1)
        income = (base_roll + prof_bonus) * avg_stat_multiplier
        final_multiplier = 0.1 if is_exhausted else 1.0
        final_income = int(max(income * final_multiplier, 5))
        state.money += final_income

        # 熟练度与经验
        iq_val = eff_stats.get("iq", 6)
        iq_bonus = 1.0 + max(0, (iq_val - 6) * 0.05)
        income_factor = 1.6 * math.log(final_income + 1, 2)
        prof_penalty = 1.0 + (prof / 300.0) ** 1.5
        raw_prof_gain = (income_factor / prof_penalty) * iq_bonus
        if is_exhausted: raw_prof_gain *= 0.1
        prof_gain = max(1, int(raw_prof_gain))
        xp_gain = max(1, int(prof_gain * 0.5))
        leveled_up = state.gain_xp(xp_gain)
        state.gain_proficiency(route_id, prof_gain)

        # 消耗计算
        hunger_cost = job_info["cost_hunger"]
        energy_cost = job_info["cost_energy"] + (len(state.wounds) * 2)
        if 'energy_cost' in getattr(state, 'buffs', {}):
            energy_cost = max(0, energy_cost - state.buffs['energy_cost']['value'])
        # 两种止痛类戒断分开计算：普通止痛胶囊 +3，隐藏羟考酮 +6
        def _count_withdraw(base_id):
            return sum(1 for w in state.wounds if w.split('#')[0] == base_id)
        ibuprofen_withdraw_count = _count_withdraw("w_withdraw_energy_ibuprofen")
        oxycodone_withdraw_count = _count_withdraw("w_withdraw_energy")
        hunger_cost += (ibuprofen_withdraw_count * 3) + (oxycodone_withdraw_count * 6)

        if state.hunger >= hunger_cost: state.hunger -= hunger_cost
        else:
            state.energy -= (hunger_cost - state.hunger)
            state.hunger = 0
        state.energy -= energy_cost
        if state.energy <= 0: state.energy = 0

        hunger_lost = old_hunger - state.hunger
        energy_lost = old_energy - state.energy

        # 步数与随机伤口判定
        state.job_step += 1
        state.turn = getattr(state, 'turn', 0) + 1
        msg = random.choice(job_info['work_msgs'])
        
        if is_exhausted and is_starving:
            msg = "⚠️ 你的精神与肉体双重崩溃，极度的饥饿和透支让你眼前发黑，完全靠着肌肉记忆在机械地受虐..."
            wound_chance = 0.30
        elif is_exhausted:
            msg = "⚠️ 你的精神彻底崩溃，只能在麻木地重复着工作..."
            wound_chance = 0.15
        else:
            wound_chance = 0.03
            
        if random.random() < wound_chance:
            from wound_data import WOUND_DB
            job_tags = job_info.get("stat_tags", [])
            possible_wounds = [
                w_id for w_id, w_data in WOUND_DB.items() 
                if w_id not in state.wounds 
                and w_data.get("stat") in job_tags 
                and not w_id.startswith("w_health_starve")
                and not w_id.startswith("w_withdraw_")
            ]
            if possible_wounds:
                new_wound = random.choice(possible_wounds)
                state.wounds[new_wound] = 0
                w_info = WOUND_DB[new_wound]
                msg += f"\n💥 【意外重伤】你在工作中留下了【{w_info['name']}】！它会削弱你的【{w_info['stat']}】并增加打工的消耗！"
            
        state.save_to_db()
        return {
            "success": True, "msg": msg, "money": final_income, "prof_gain": prof_gain,
            "xp_gain": xp_gain, "hunger_lost": hunger_lost, "energy_lost": energy_lost,
            "leveled_up": leveled_up, "is_exhausted": is_exhausted,
            "step": state.job_step, "state": state.to_dict()
        }
    except Exception as e:
        import traceback
        traceback.print_exc()
        return {"success": False, "error": str(e)}

# ==========================================
# 🌟 核心重构 2：事件选择与结算枢纽
# ==========================================
@app.post("/api/resolve_job_event")
def resolve_job_event(req: ResolveEventRequest):
    try:
        import random
        import uuid
        state = GameState(user_id=req.user_id)
        route_id = state.active_job
        
        if not route_id:
            return {"success": False, "error": "工作状态异常。"}
            
        # 1. 寻找事件本体 (从三大事件库中地毯式搜索)
        event_data = None
        for ev in WORK_EVENTS.get(f"{route_id}_{state.job_levels[route_id]}", []):
            if ev["id"] == req.event_id: event_data = ev
        if not event_data and req.event_id in PROMOTE_EVENTS:
            event_data = PROMOTE_EVENTS[req.event_id]
        if not event_data and req.event_id in UNLOCK_EVENTS:
            event_data = UNLOCK_EVENTS[req.event_id]
            
        if not event_data:
            return {"success": False, "error": "事件数据丢失。"}

        # 2. 如果是普通事件，计入"已触发"列表，永久封杀
        if not hasattr(state, 'triggered_events'): state.triggered_events = []
        if req.event_id not in state.triggered_events:
            state.triggered_events.append(req.event_id)
            
        # 3. 提取玩家选项与结果判定 (50%基准 + 直觉加成)
        if req.option_idx == 99:
            chosen_opt = event_data["hidden_option"]
        else:
            chosen_opt = event_data["options"][req.option_idx]
            
        outcomes = chosen_opt["outcomes"]
        
        # 获取有效直觉属性
        eff_stats = state.get_effective_stats()
        intuition_val = eff_stats.get("intuition", 10)
        
        # 计算好结局概率：基准 50%，从 7 点开始每多 1 点加 2%
        bonus_chance = max(0, (intuition_val - 7) * 0.02)
        good_chance = 0.50 + bonus_chance
        
        # 兜底限制（最高 100%，最低 50%）
        good_chance = max(0.50, min(1.0, good_chance))
        
        # 随机判定：索引 0 永远是好结局，索引 1 永远是坏结局
        if random.random() < good_chance:
            final_outcome = outcomes[0]  # 触发好结局
        else:
            # 兼容性防御：万一有的选项（如升职）只有一个结局，防止越界报错
            final_outcome = outcomes[1] if len(outcomes) > 1 else outcomes[0]
                
        # 4. 结算常规数值 (饥饿、心力、钱、人品、熟练度)
        old_hunger = getattr(state, 'hunger', 100)
        old_energy = state.energy
        
        # 饥饿结算
        hunger_change = final_outcome.get("hunger", 0)
        if hunger_change < 0:
            if state.hunger >= abs(hunger_change): state.hunger += hunger_change
            else:
                shortfall = abs(hunger_change) - state.hunger
                state.hunger = 0
                state.energy -= shortfall
        else:
            state.hunger = min(state.get_max_hunger(), state.hunger + hunger_change)
            
        # 心力与金钱结算
        state.energy = min(200, max(0, state.energy + final_outcome.get("energy", 0)))
        state.money += final_outcome.get("money", 0)
        
        # 人品结算
        karma_change = final_outcome.get("karma", 0)
        if karma_change != 0:
            state.karma = max(0, min(100, getattr(state, 'karma', 50) + karma_change))

        # 熟练度与经验结算
        prof_gain = final_outcome.get("prof", 0)
        if prof_gain > 0:
            state.gain_proficiency(route_id, prof_gain)
            
        xp_gain = 25 
        leveled_up = state.gain_xp(xp_gain)

        # 物品与伤口实体结算
        given_item = final_outcome.get("give_item")
        if given_item:
            state.add_item(given_item)
            
        given_wound = final_outcome.get("give_wound")
        if given_wound:
            import uuid
            unique_w_id = f"{given_wound}#{uuid.uuid4().hex[:8]}"
            state.wounds[unique_w_id] = 0 

        # ==========================================
        # 🌟 统一组装：完美版【结算清单】 🌟
        # ==========================================
        stats_msg = "\n"
        has_stats = False

        money_change = final_outcome.get("money", 0)
        if money_change != 0:
            stats_msg += f"\n💰 资产: {'+' if money_change > 0 else ''}{money_change}"
            has_stats = True
            
        energy_change = final_outcome.get("energy", 0)
        if energy_change != 0:
            stats_msg += f"\n🩸 心力: {'+' if energy_change > 0 else ''}{energy_change}"
            has_stats = True
            
        if hunger_change != 0: 
            stats_msg += f"\n🍔 饥饿: {'+' if hunger_change > 0 else ''}{hunger_change}"
            has_stats = True
            
        if prof_gain > 0:
            stats_msg += f"\n🛠️ 熟练度: +{prof_gain}"
            has_stats = True

        if karma_change != 0:
            stats_msg += f"\n☯️ 人品: {'+' if karma_change > 0 else ''}{karma_change}"
            has_stats = True

        if given_item:
            item_info = get_any_item(given_item)
            if item_info:
                stats_msg += f"\n🎁 获得物品: 【{item_info['name']}】"
                has_stats = True

        if given_wound:
            from wound_data import WOUND_DB
            w_info = WOUND_DB.get(given_wound)
            if w_info:
                stats_msg += f"\n💥 遭受创伤: 【{w_info['name']}】"
                has_stats = True

        # 如果清单里有内容，追加到剧情文本末尾
        if has_stats:
            final_outcome["msg"] += stats_msg

        # 7. 升职与路线解锁处理 (is_promo / unlock_route)
        is_promo = False
        if final_outcome.get("is_promo"):
            state.job_levels[route_id] = state.job_levels.get(route_id, 1) + 1
            is_promo = True
            
        unlock_route = final_outcome.get("unlock_route")
        if unlock_route and unlock_route not in state.job_levels:
            state.job_levels[unlock_route] = 1 
            state.proficiencies[unlock_route] = 0 
            is_promo = True 

        # 打工步数推进
        state.job_step += 1
        state.turn = getattr(state, 'turn', 0) + 1
        is_exhausted = (state.energy <= 0)
        
        state.save_to_db()
        return {
            "success": True, 
            "msg": final_outcome["msg"],
            "money": final_outcome.get("money", 0),
            "prof_gain": prof_gain,
            "xp_gain": xp_gain,
            "hunger_lost": old_hunger - state.hunger, 
            "energy_lost": old_energy - state.energy,
            "leveled_up": leveled_up,
            "is_exhausted": is_exhausted,
            "is_promo": is_promo,
            "step": state.job_step,
            "state": state.to_dict()
        }
    except Exception as e:
        import traceback
        traceback.print_exc()
        return {"success": False, "error": str(e)}

@app.post("/api/get_gift_shop")
def get_gift_shop(req: GameRequest):
    """获取普通礼品店货架"""
    try:
        state = GameState(user_id=req.user_id)
        shelf_details = []
        for key in getattr(state, 'shop_shelf', []):
            if key is None:
                shelf_details.append(None)
            else:
                item = get_any_item(key)
                shelf_details.append({
                    "key": key, "name": item['name'], "price": int(item['price']), 
                    "desc": item['desc'], "is_unique": False
                })
        
        inv_details = [{"key": k, "name": get_any_item(k)['name'], "desc": get_any_item(k)['desc'], "type": get_any_item(k)['type']} for k in state.inventory if get_any_item(k)]

        return {"success": True, "shelf": shelf_details, "inventory": inv_details, "state": state.to_dict()}
    except Exception as e:
        return {"success": False, "error": str(e)}

@app.post("/api/get_mystery_shop")
def get_mystery_shop(req: GameRequest):
    """获取神秘商店货架 (包含门禁判断)"""
    try:
        state = GameState(user_id=req.user_id)
        state.reset_mystery_chat_daily_if_needed()
        
        # 🌟 门禁判断：不报错，而是传回一个布尔值告诉前端“被锁了”
        is_locked = getattr(state, 'karma', 50) < 100
        
        shelf_details = []
        if not is_locked:
            for key in getattr(state, 'mystery_shelf', []):
                item = get_any_item(key)
                if item:
                    shelf_details.append({
                        "key": key, "name": item['name'], "price": int(item['price']), 
                        "desc": item['desc'], "is_unique": True
                    })
                
        inv_details = [{"key": k, "name": get_any_item(k)['name'], "desc": get_any_item(k)['desc'], "type": get_any_item(k)['type']} for k in state.inventory if get_any_item(k)]

        return {
            "success": True, 
            "is_locked": is_locked, # 发送给前端决定显示什么画面
            "shelf": shelf_details, 
            "inventory": inv_details, 
            "mystery_chat_state": {
                "rounds_left": max(0, 3 - getattr(state, "mystery_chat_rounds_used", 0)),
                "is_active": getattr(state, "mystery_chat_active", False),
                "question": getattr(state, "mystery_chat_question", ""),
                "solved_today": getattr(state, "mystery_chat_solved_today", False),
                "exhausted_today": getattr(state, "mystery_chat_exhausted_today", False),
                "history": getattr(state, "mystery_chat_history", [])
            },
            "state": state.to_dict()
        }
    except Exception as e:
        return {"success": False, "error": str(e)}

@app.post("/api/buy_item")
def buy_item(req: BuyRequest):
    """统一购买接口"""
    try:
        state = GameState(user_id=req.user_id)
        
        # 判断是在操作哪个货架
        shelf = getattr(state, 'mystery_shelf', []) if req.shop_type == 'mystery' else getattr(state, 'shop_shelf', [])
        
        if req.item_idx >= len(shelf) or not shelf[req.item_idx]:
            return {"success": False, "error": "这个位置已经空了。"}
            
        item_key = shelf[req.item_idx]
        item_data = get_any_item(item_key)
        price = int(item_data['price'])
        
        if state.money < price:
            return {"success": False, "error": "钱不够。"}
            
        state.money -= price
        state.add_item(item_key)
        if item_data.get('is_unique'):
            state.bought_unique_items.add(item_data.get("canonical_key", item_key))

        if req.shop_type == 'mystery':
            shelf.pop(req.item_idx)
        else:
            shelf[req.item_idx] = None
        state.save_to_db()
        
        return {"success": True, "state": state.to_dict(), "message": f"✅ 购买成功！获得了【{item_data['name']}】。"}
    except Exception as e:
        return {"success": False, "error": str(e)}

@app.post("/api/mystery_chat")
def mystery_chat(req: MysteryChatRequest):
    """神秘商店老板会话：首次出题；后续判题；正确则上架候选物品。"""
    ENDING_LINE = "大衣里的庞大轮廓缓缓后靠，袖口掠过一抹黑白毛色。它把温热的茶盏轻轻推到你手边：『今天就到这里，下一块碎片会在你该看见的时候出现。』"
    SILENT_LINE = "那道裹在宽厚大衣里的身影没有再开口，只把茶盏往你这边推近半寸。你从那份安静里读懂了意思：今晚的会话已经封缄。"
    try:
        state = GameState(user_id=req.user_id)
        state.reset_mystery_chat_daily_if_needed()

        if getattr(state, "karma", 50) < 100:
            return {"success": False, "error": "你还无法看清这条深巷。"}

        # 当天已结束（成功或次数耗尽）后再次聊天 -> 沉默
        if state.mystery_chat_solved_today or state.mystery_chat_exhausted_today:
            return {
                "success": True,
                "reply": SILENT_LINE,
                "question": "",
                "is_correct": False,
                "is_finished": True,
                "rounds_left": 0,
                "state": state.to_dict()
            }

        # 进入首次会话：抽取一个还未消耗的 mystery 物品作为候选，并让老板出题
        if not state.mystery_chat_active:
            from item_data import ITEM_DB
            import random

            candidate_pool = []
            consumed = getattr(state, "mystery_consumed_items", set())
            bought = getattr(state, "bought_unique_items", set())
            listed = set(getattr(state, "mystery_shelf", []))

            for key, data in ITEM_DB.items():
                if data.get("type") != "shop":
                    continue
                if data.get("is_legacy_alias"):
                    continue
                if data.get("shop_group") != "mystery":
                    continue
                if data.get("canonical_key", key) in consumed:
                    continue
                if data.get("canonical_key", key) in bought:
                    continue
                if key in listed:
                    continue
                if data.get("is_hidden") and key not in getattr(state, "unlocked_hidden_items", set()):
                    continue
                candidate_pool.append(key)

            if not candidate_pool:
                state.mystery_chat_exhausted_today = True
                state.mystery_chat_active = False
                state.save_to_db()
                return {
                    "success": True,
                    "reply": "旧大衣微微起伏，柜台后的影子传来一声近乎安抚的轻哼：『今晚先不用试炼了。你该拿到的线索不会缺席，先去陪她。』",
                    "question": "",
                    "is_correct": False,
                    "is_finished": True,
                    "rounds_left": 0,
                    "state": state.to_dict()
                }

            candidate_key = random.choice(candidate_pool)
            candidate_item = get_any_item(candidate_key)
            state.mystery_chat_candidate_item = candidate_key
            state.mystery_chat_active = True
            state.mystery_chat_rounds_used = 1
            state.mystery_consumed_items.add(candidate_key)

            system_prompt = load_prompt_file("mystery_chat_start.txt")
            user_prompt = (
                f"玩家开场白：{req.user_text}\n"
                f"候选物品名称：{candidate_item['name']}\n"
                f"候选物品描述：{candidate_item['desc']}\n"
                "当日历史会话：无（这是今日首轮）\n"
                "请按系统要求输出 JSON。"
            )
            data = call_mystery_llm(system_prompt, user_prompt)
            reply = data.get("reply", "老板沉默地看着你。")
            question = data.get("question", f"如果你只能为妹妹争一次生路，你会怎么做？（线索：{candidate_item['name']}）")

            state.mystery_chat_question = question
            state.mystery_chat_history.append({
                "round": 1,
                "user": req.user_text,
                "boss_reply": reply,
                "question": question,
                "is_correct": None
            })
            state.save_to_db()
            return {
                "success": True,
                "reply": reply,
                "question": question,
                "is_correct": False,
                "is_finished": False,
                "rounds_left": max(0, 3 - state.mystery_chat_rounds_used),
                "state": state.to_dict()
            }

        # 持续会话：判定回答
        candidate_key = state.mystery_chat_candidate_item
        candidate_item = get_any_item(candidate_key) if candidate_key else None
        if not candidate_item:
            state.mystery_chat_active = False
            state.mystery_chat_exhausted_today = True
            state.save_to_db()
            return {"success": False, "error": "候选物品异常，请明天再来。"}

        state.mystery_chat_rounds_used += 1
        system_prompt = load_prompt_file("mystery_chat_judge.txt")
        history_lines = []
        for h in getattr(state, "mystery_chat_history", []):
            history_lines.append(
                f"第{h.get('round')}轮|你:{h.get('user','')}|老板:{h.get('boss_reply','')}|题目:{h.get('question','')}|判定:{h.get('is_correct')}"
            )
        history_block = "\n".join(history_lines) if history_lines else "无"
        user_prompt = (
            f"题目：{state.mystery_chat_question}\n"
            f"候选物品名称：{candidate_item['name']}\n"
            f"候选物品描述：{candidate_item['desc']}\n"
            f"当日历史会话：\n{history_block}\n"
            f"玩家回答：{req.user_text}\n"
            "请按系统要求输出 JSON。"
        )
        data = call_mystery_llm(system_prompt, user_prompt)
        reply = data.get("reply", "老板没有表情地点了点头。")
        is_correct = bool(data.get("is_correct", False))
        state.mystery_chat_history.append({
            "round": state.mystery_chat_rounds_used,
            "user": req.user_text,
            "boss_reply": reply,
            "question": state.mystery_chat_question,
            "is_correct": is_correct
        })

        if is_correct:
            if candidate_key not in state.mystery_shelf:
                state.mystery_shelf.append(candidate_key)
            state.mystery_chat_solved_today = True
            state.mystery_chat_active = False
            state.mystery_chat_question = ""
            state.mystery_chat_candidate_item = None
            state.save_to_db()
            return {
                "success": True,
                "reply": f"{reply}\n\n{ENDING_LINE}",
                "question": "",
                "is_correct": True,
                "is_finished": True,
                "rounds_left": 0,
                "state": state.to_dict()
            }

        # 判定失败，检查次数是否耗尽
        if state.mystery_chat_rounds_used >= 3:
            state.mystery_chat_exhausted_today = True
            state.mystery_chat_active = False
            state.mystery_chat_question = ""
            state.mystery_chat_candidate_item = None
            state.save_to_db()
            return {
                "success": True,
                "reply": f"{reply}\n\n{ENDING_LINE}",
                "question": "",
                "is_correct": False,
                "is_finished": True,
                "rounds_left": 0,
                "state": state.to_dict()
            }

        # 失败但还可继续
        state.save_to_db()
        return {
            "success": True,
            "reply": reply,
            "question": state.mystery_chat_question,
            "is_correct": False,
            "is_finished": False,
            "rounds_left": max(0, 3 - state.mystery_chat_rounds_used),
            "state": state.to_dict()
        }
    except Exception as e:
        return {"success": False, "error": str(e)}

# 👇 替换原有的 refresh_shop 接口
@app.post("/api/refresh_shop")
def refresh_shop(req: GameRequest):
    try:
        state = GameState(user_id=req.user_id)
        if state.money < 50:
            return {"success": False, "error": "老板冷笑：『连 50 块都拿不出，还想挑三拣四？』"}
            
        state.money -= 50
        state.refresh_shop()
        state.save_to_db()
        return {"success": True, "message": "老板收下钱，发出一声沉闷的哼笑，从柜台下翻出了新的东西……", "state": state.to_dict()}
    except Exception as e:
        return {"success": False, "error": str(e)}

# 👇 新增处理暗语的接口
@app.post("/api/shop_unlock")
def shop_unlock(req: ShopUnlockRequest):
    try:
        state = GameState(user_id=req.user_id)
        from item_data import ITEM_DB
        unlocked_count = 0
        
        for key, data in ITEM_DB.items():
            if data.get("type") == "shop" and data.get("is_hidden"):
                # 跳过 legacy alias，避免重复 key 入库/上架
                if data.get("is_legacy_alias"):
                    continue
                if data.get("unlock_word") == req.password and key not in state.unlocked_hidden_items:
                    state.unlocked_hidden_items.add(key)
                    unlocked_count += 1

                    # 售卖归属：根据 shop_group 决定上架到礼品店还是神秘店
                    shop_group = data.get("shop_group", "gift")
                    target_shelf = state.shop_shelf if shop_group == "gift" else state.mystery_shelf

                    # 如果是 unique 且已经购买过，就不再强行上架（避免重复购买）
                    if data.get("is_unique") and key in getattr(state, "bought_unique_items", set()):
                        continue

                    # 如果该物品已经在目标货架上，避免重复插入
                    if key in target_shelf:
                        continue

                    # 强行上架逻辑：寻找空位
                    placed = False
                    for i in range(len(target_shelf)):
                        if target_shelf[i] is None:
                            target_shelf[i] = key
                            placed = True
                            break

                    # 如果槽位全满，随机顶掉一个商品
                    if not placed and len(target_shelf) > 0:
                        import random
                        idx = random.randint(0, len(target_shelf) - 1)
                        target_shelf[idx] = key

        if unlocked_count > 0:
            msg = f"老板：『很好……既然你想起来了，这些残片就有资格给你了。去面对那宿命吧。』\n✨ 老板从背后的暗门里取出 {unlocked_count} 件神秘商品强行摆在了货架上！"
        else:
            msg = "老板深深地看了你一眼：『你已经拿走了属于你的那份指引。命运的齿轮，必须靠你自己去转动了。』"
            
        state.save_to_db()
        return {"success": True, "message": msg, "state": state.to_dict()}
    except Exception as e:
        return {"success": False, "error": str(e)}
    
# ==========================================
# 黑夜陪伴与聊天系统 API
# ==========================================

@app.post("/api/go_to_night")
def go_to_night(req: GameRequest):
    try:
        state = GameState(user_id=req.user_id)
        state.active_job = None
        state.job_step = 0
        state.hunger = max(0, getattr(state, 'hunger', 100) - 30)
        state.withdraw_alerts = []
        
        import random
        import uuid
        # (保留你原有的毒瘾戒断判定逻辑... 略去注释以节省空间，如果原有代码在，请保留那一段循环)
        for med_id, addiction_val in getattr(state, 'addictions', {}).items():
            if addiction_val <= 0: continue
            buff_active = any(b_data.get('source') == med_id for b_data in getattr(state, 'buffs', {}).values())
            if buff_active: continue
            wound_map = {
                "buff_health_1": "w_withdraw_health_energy_drink",
                "buff_intuition_1": "w_withdraw_intuition_nicotine",
                "buff_eq_1": "w_withdraw_eq_anxiolytic",
                "buff_iq_1": "w_withdraw_iq_caffeine",
                "buff_energy_1": "w_withdraw_energy_ibuprofen",
                "buff_hidden_health_1": "w_withdraw_health",
                "buff_hidden_intuition_1": "w_withdraw_intuition",
                "buff_hidden_eq_1": "w_withdraw_eq",
                "buff_hidden_iq_1": "w_withdraw_iq",
                "buff_hidden_energy_1": "w_withdraw_energy",
                "hidden_buff_health_1": "w_withdraw_health",
                "hidden_buff_intuition_1": "w_withdraw_intuition",
                "hidden_buff_eq_1": "w_withdraw_eq",
                "hidden_buff_iq_1": "w_withdraw_iq",
                "hidden_buff_energy_1": "w_withdraw_energy"
            }
            target_wound = wound_map.get(med_id)
            if not target_wound: continue
            if any(w.startswith(target_wound) for w in state.wounds): continue
            if random.randint(1, 100) <= addiction_val:
                unique_w_id = f"{target_wound}#{uuid.uuid4().hex[:8]}"
                state.wounds[unique_w_id] = 0
                from wound_data import WOUND_DB
                w_name = WOUND_DB[target_wound]['name']
                state.withdraw_alerts.append(f"⚠️ 药瘾发作！停药给你带来创伤：【{w_name}】")
        
        if getattr(state, 'is_tutorial_night', False):
            state.visited_today = True
            state.save_to_db()
            return {"success": True, "can_enter": True, "event_script": [{"text": "【淼淼紧紧抱着小熊，期待地看着你。】", "bg": "tut_11_miao.jpg"}], "state": state.to_dict()}
            
        event_script = []
        loc = getattr(state, 'location', 'cinema')
        tier = state.current_tier
        days = getattr(state, 'days_in_tier', 0)
        
        # --- 🩸 女主已死的剧本分支 ---
        if getattr(state, 'is_miaomiao_dead', False):
            # 判断是否是第一次发现她不在了
            if not getattr(state, 'has_seen_death_event', False):
                state.has_seen_death_event = True # 看过了，以后不再播
                
                if loc == 'cinema':
                    event_script.extend([
                        {"text": "你像往常一样，带着满身的疲惫和一丝期盼来到深渊私影。然而，前台并没有让你交包厢费。", "bg": "bg_black"},
                        {"text": "『别找了，淼淼已经不在了。』前台打着游戏，语气里没有一丝波澜，『她最近心情差得很，昨晚发了高烧，连客人都接不了。老板嫌晦气，直接让她滚蛋了。』"},
                        {"text": "你愣在原地，浑身的血液仿佛瞬间冻结。『她病成那样，能去哪？！』"},
                        {"text": "『我怎么知道？店里可不养闲人，更不包吃住。估计不知道死在哪了吧。』前台嗤笑地说。"},
                        {"text": "你疯了一样冲出大门。可是在这个吃人的钢铁丛林里，一个没有身份、发着高烧的虚弱女孩，就像一滴水落入了浑浊的大海。你根本不知道去哪里找她。"},
                        {"text": "极度的懊悔与痛苦像尖刀一样将你的心脏生生撕裂。你痛恨自己，痛恨自己为什么没能多赚一点钱早点带她离开……"}
                    ])
                else: # Hospital
                    event_script.extend([
                        {"text": "因为缺乏高昂的治疗费，淼淼得不到有效治疗，病情极速恶化。今天傍晚，你突然收到了医院发来的病危通知书！", "bg": "bg_black"},
                        {"text": "你疯了一样打了三个专车，脚不沾地地赶往医院，却还是晚了一步。病床已经空了。"},
                        {"text": "护士冷漠地把你拦在外面：『家属是吧？病人自愿签署了遗体和器官捐赠协议，已经被推走了。』你如遭雷击，瘫坐在地。"},
                        {"text": "这时，旁边病床的老太太走过来，抚着你的肩膀叹气：『多好的女孩啊……她走的前一晚，还在高烧中念叨你什么时候能来看她。』"},
                        {"text": "『但半夜突然来了几个戴着口罩、我从没见过的医生。他们说要做什么特殊检查，把她带到了那个冰冷的地下室……』老太太压低了声音，『她再被送回来的时候，就没动静了。』"},
                        {"text": "彻骨的寒意与极度的自责瞬间吞噬了你。你甚至没能见她最后一面。"}
                    ])
            else:
                # 以后无数个夜晚的常规行尸走肉状态
                event_script.extend([
                    {"text": "夜幕降临，你拖着疲惫的身躯结束了一天的工作，像个孤魂野鬼一样游荡在都市里。", "bg": "bg_black"},
                    {"text": "你呆滞地望着那铁幕一般的黑色天空。这座吃人的城市依然在运转，但你唯一的锚点已经被彻底绞碎了。"},
                    {"text": "你在寒风中游荡，直到悲痛耗尽了最后一点心力而昏睡过去..."}
                ])
                
            res = generate_overnight_script(state)
            event_script.extend(res["event_script"])
            if not res.get("is_combat"):
                is_alive = state.new_day()
                if not is_alive: state.clear_save()
                return {"success": True, "can_enter": False, "is_game_over": not is_alive, "event_script": event_script, "state": state.to_dict()}
            else:
                state.save_to_db()
                return {"success": True, "is_combat": True, "can_enter": False, "event_script": event_script, "skills": res["skills"], "state": state.to_dict()}            
        # --- 🏥 场景演进与门禁判定 ---

        # 1. 从私影 -> 医院的突发转折 (Tier 2, 第二天起) - 必定触发版
        if tier == 2 and loc == 'cinema' and days >= 1: 
            state.location = 'hospital'
            loc = 'hospital'
            
            # 无论多少钱，强行扣除1000，允许负债！
            state.money -= 1000
            event_script.extend([
                {"text": "你像往常一样来到深渊私影，却被前台告知淼淼不在了。她好像突然生了很重的病，被救护车拉走了！", "bg": "bg_black"},
                {"text": "你心急火燎地赶到医院，却被保安粗暴地拦在病区外。直到你咬牙付清了高达 1000 元的单日特需住院费，才得以进入。", "sysMsg": "💰 资产 -1000"},
                {"text": "推开病房门，你看到淼淼脸色惨白地躺在病床上，手背上插着输液管。看到你，她原本暗淡的眼睛瞬间亮了起来，虚弱却用力地紧紧搂住你。"},
                {"speaker": "淼淼", "text": "『我还以为……你不会来了，以为再也见不到你了……』"},
                {"text": "你红着眼眶安抚她。她告诉你，她太想和你永远在一起，于是拼命想回忆起过去。但每次想到，都会头疼欲裂。"},
                {"speaker": "淼淼", "text": "『晚上还会做可怕的梦……梦里我总是被丢下一个人，周围全都是追杀我的怪物……然后我就彻底烧得起不来了。』"},
                {"text": "主治医生把你叫到走廊，神色凝重：『病人患的是“特发性记忆剥离综合征伴急性器质性衰竭”。不知道什么时候能好，但必须每天住院进行高强度靶向输液，否则高烧随时会危及生命。』"},
                {"text": "你隔着玻璃看着她单薄的身影，暗暗发誓：无论多难，就算把命卖给这座城市，也一定要治好她。"}
            ])
            state.visited_today = True
            state.save_to_db()
            return {"success": True, "can_enter": True, "event_script": event_script, "state": state.to_dict()}
        
        # 2. 正常私影 (Tier 1, 或 Tier 2 第一天)
        if loc == 'cinema':
            # 🌟 EQ 路线满级特效：前台熟络，价格优惠
            is_eq_max = state.job_levels.get('eq', 0) >= 5
            entry_fee = 350 if is_eq_max else 500
            
            if state.money < entry_fee:
                if is_eq_max:
                    event_script.extend([
                        {"text": "前台看到你进来，讨好地站起身，但看到你刷不出钱，只能尴尬地陪笑：『哥，三百五真的是成本价了……咱们店也得交房租发工资，这真少不了了。』", "bg": "bg_black"},
                        {"text": "你只能绝望地站在门外，无力感像铅锤一样坠在心底。今天你见不到淼淼了..."}
                    ])
                else:
                    event_script.extend([
                        {"text": "前台冷冷地拦住了你：『怎么，连 500 块都拿不出来还想进去？』", "bg": "bg_black"},
                        {"text": "你只能绝望地站在门外，无力感像铅锤一样坠在心底。今天你见不到淼淼了..."}
                    ])
                res = generate_overnight_script(state)
                event_script.extend(res["event_script"])
                if not res.get("is_combat"):
                    is_alive = state.new_day()
                    if not is_alive: state.clear_save()
                    return {"success": True, "can_enter": False, "is_game_over": not is_alive, "event_script": event_script, "state": state.to_dict()}
                else:
                    state.save_to_db()
                    return {"success": True, "is_combat": True, "can_enter": False, "event_script": event_script, "skills": res["skills"], "state": state.to_dict()}
            else:
                state.money -= entry_fee
                if is_eq_max:
                    event_script.extend([
                        {"text": "你刚跨进店门，前台熟络地递给你一支烟，讨好地站起身：『哟，这不是*总嘛。今天还是老规矩，给你按成本价算，多帮我们宣传宣传就行~』", "bg": "bg_black", "sysMsg": f"💰 资产 -{entry_fee}"},
                        {"text": "红蓝交织的幽光里，淼淼情不自禁地对你露出疲惫却甜蜜的笑。"}
                    ])
                else:
                    event_script.extend([
                        {"text": "夜幕降临，你支付了 500 元包厢费，推开了那扇厚重的隔音门。", "bg": "bg_black", "sysMsg": "💰 资产 -500"},
                        {"text": "红蓝交织的幽光里，淼淼情不自禁地对你露出疲惫却甜蜜的笑。"}
                    ])
                state.visited_today = True
                state.save_to_db()
                return {"success": True, "can_enter": True, "event_script": event_script, "state": state.to_dict()}

        # 3. 医院日常 (Tier 2/3 Hospital)
        if loc == 'hospital':
            if tier == 2:
                # 🌟 医院路线满级特效：主任照顾，低价供药
                is_hosp_max = state.job_levels.get('hospital', 0) >= 3
                hosp_fee = 800 if is_hosp_max else 1000
                
                if state.money < hosp_fee:
                    if is_hosp_max:
                        event_script.extend([
                            {"text": "你来到医院，科室主任答应优先给你低价供药，但你连 800 元的特价治疗费都刷不出来。", "bg": "bg_black"},
                            {"text": "护士阴阳怪气地说：『实在不好意思，这种特效药非常稀缺，既然您付不出钱，我们得优先供应给其他病情更重的病人了。』说着拔掉了淼淼的输液管。"},
                            {"text": "因为停药，她很快再次陷入了高烧与梦魇，颤抖着呼唤你的名字。"},
                            {"text": "你被请出病区，在走廊冰冷的铁椅上抱着头，内疚与无力感将你吞噬。"}
                        ])
                    else:
                        event_script.extend([
                            {"text": "你来到医院，发现病房门口计费终端的红灯亮着。你的余额连 1000 元的治疗费都刷不出来。", "bg": "bg_black"},
                            {"text": "护士冷漠地拔掉了淼淼的输液管。因为停药，她很快再次陷入了高烧与梦魇，颤抖着呼唤你的名字。"},
                            {"text": "你被赶出病区，在走廊冰冷的铁椅上抱着头，内疚与无力感将你吞噬。"}
                        ])
                    res = generate_overnight_script(state)
                    event_script.extend(res["event_script"])
                    if not res.get("is_combat"):
                        is_alive = state.new_day()
                        if not is_alive: state.clear_save()
                        return {"success": True, "can_enter": False, "is_game_over": not is_alive, "event_script": event_script, "state": state.to_dict()}
                    else:
                        state.save_to_db()
                        return {"success": True, "is_combat": True, "can_enter": False, "event_script": event_script, "skills": res["skills"], "state": state.to_dict()}
                else:
                    state.money -= hosp_fee
                    if is_hosp_max:
                        event_script.extend([
                            {"text": "因为工作的缘故，你认得科室主任，而且承诺找到“优质样本”先供给他，所以他“慷慨地”答应用内部渠道来提供这种特效药，每天只需要 800 元。", "bg": "bg_black", "sysMsg": f"💰 资产 -{hosp_fee}"},
                            {"text": "你在终端上刷了800元的治疗费后，推开了病房的门。"},
                            {"text": "听着监护仪单调的滴答声，淼淼脸色苍白，但看到你来，她还是努力挤出了一个让你安心的微笑。"}
                        ])
                    else:
                        event_script.extend([
                            {"text": "你咬牙在终端上刷了 1000 元的特需治疗费，推开了病房的门。", "bg": "bg_black", "sysMsg": "💰 资产 -1000"},
                            {"text": "听着监护仪单调的滴答声，淼淼脸色苍白，但看到你来，她还是努力挤出了一个让你安心的微笑。"}
                        ])
                    state.visited_today = True
                    state.save_to_db()
                    return {"success": True, "can_enter": True, "event_script": event_script, "state": state.to_dict()}
            elif tier == 3:
                if days == 1:
                    event_script.extend([
                        {"text": "你来到医院，主治医生看着最新的检查报告，语气里透着难以置信：『奇迹……她的各项指标都在惊人地恢复。暂时不需要昂贵的靶向药了。』", "bg": "bg_black"},
                        {"text": "『再留院观察两天，没问题的话就可以办出院手续了。』"},
                        {"text": "你走进病房，淼淼的气色红润了许多，握着你的手，眼睛里充满了对未来的期待。"}
                    ])
                elif days == 2:
                    event_script.extend([
                        {"text": "今天的复查一切正常。医生通知你，明天就可以带她出院了。", "bg": "bg_black"},
                        {"text": "病房里，淼淼已经在开心地收拾着少得可怜的行李，像只期盼春天的小鸟。"}
                    ])
                else: # days >= 3
                    state.location = 'apartment'
                    event_script.extend([
                        {"text": "终于等到了出院这一天。你牵着她的手，走出了那栋散发着福尔马林味道的白色大楼。", "bg": "bg_black"},
                        {"text": "你打车带她来到了这座城市边缘，你最近租下并打扫干净的一间小公寓。"},
                        {"text": "推开门，温暖的黄色灯光洒在旧沙发上。她环顾四周，眼泪扑簌簌地掉下来，紧紧地抱住了你：『哥哥……我们终于有家了。』"}
                    ])
                state.visited_today = True
                state.save_to_db()
                return {"success": True, "can_enter": True, "event_script": event_script, "state": state.to_dict()}

        # 4. 公寓日常 (Tier 3 Apartment) 及 终局倒计时
        if loc == 'apartment':
            event_script = []
            
            # A. 第0天 (倒计时归零)：强制触发终局之战！
            if getattr(state, 'doomsday_active', False) and getattr(state, 'doomsday_days_left', 17) <= 0:
                wings_desc = "完美无瑕、神圣不可直视的六翼光芒" if getattr(state, 'unlocked_true_wings', False) else "残破却依然燃烧着复仇怒火的光翼"
                
                event_script.extend([
                    {"text": "这一天终于到了。没有恐惧，没有慌乱，你和妹妹异常平静地躺在床上，紧紧搂着彼此，仿佛只要有对方的体温在，就能面对一切粉身碎骨的结局。", "bg": "bg_apartment"},
                    {"text": "就在最后一丝阳光被黑暗吞噬的瞬间——\n狂风骤起！天空被撕裂出凄厉的血光，透出的乌云如无边的浑浊海水般翻涌倒灌，狂风卷起杂物砸得窗户哐哐作响！"},
                    {"text": "咚。咚。咚。沉闷的脚步声响起。那个总是裹着宽大风衣的神秘商店老板，无声无息地从室内的阴影中踏出。"},
                    {"speaker": "老板", "text": "（人类的伪装剥落，化作一尊散发着太极阴阳气息的庞大熊猫巨兽）『两位殿下，隐忍的寒冬终于结束。』"},
                    {"speaker": "老板", "text": "（他卸下背上的黑箱，郑重地放在面前地上）『自坠落之日起，我便伪装成商贩在这座城市的中一点点赎回你们散落的权柄残片。如今，拔剑的时刻已至。』"},
                    {"text": "话音刚落，庞大的熊猫巨兽化作一道耀眼的黑白流光，直直坠入你们腰间，凝结成一枚流转着太极气息的阴阳护身符。"},
                    {"text": f"黑箱随之开启，历经千万年风霜的秘银铠甲发出了渴望鲜血的嗡鸣。属于神使的权柄彻底复苏，{wings_desc}，轰然重现！"},
                    {"text": "就在光翼重现的同一瞬间——\n一道裹挟着嫉妒与狂怒的幽蓝光柱从窗外轰然射入，犹如极光般瞬间砸碎了你们所在的现实维度！"},
                    {"text": "周围的现实如镜般破碎，你们瞬间置身于一片电闪雷鸣的苍穹战场之上！"},
                    {"text": "那个在梦中见过无数次的苍白男人，头生双角，手持一把滴血的庞大巨镰，瞬间闪现到了你们背后。无数不可名状的扭曲恶兽在四周看似空无一物的天空中浮现，盘绕嘶吼。"},
                    {"speaker": "白色恶魔", "text": "『神族……你们回来多少次，我就撕碎你们多少次！』他眼底喷涌着骇人的幽蓝怒火，『既然人间的欲望和泥泞困不住你们，我就亲自把你们再次碾碎成泥！』"},
                    {"text": "你们把彼此护在身后，握紧了手中灼热的锋刃。终局之战，不死不休！", "sysMsg": "⚠️ 最终梦魇降临！"}
                ])
                state.combat_state = {
                    "enemy_id": "final_boss", "enemy_name": "苍穹之上的篡夺者",
                    "enemy_hp": 9999, "enemy_max_hp": 9999, "enemy_atk": 200, 
                    "player_ap": 5, "player_hp": state.energy, "player_max_hp": state.energy,
                    "player_dodge": False, "enemy_stunned": False, "logs": []
                }
                state.save_to_db()
                from skill_data import SKILLS
                skill_list = [dict(id=k, **v) for k, v in SKILLS.items()]
                return {"success": True, "is_combat": True, "can_enter": False, "event_script": event_script, "skills": skill_list, "state": state.to_dict()}

            # B. 倒计时剩余 3 天：前世惨烈回忆
            elif getattr(state, 'doomsday_active', False) and getattr(state, 'doomsday_days_left', 17) == 3 and not getattr(state, 'has_seen_past_life', False):
                state.has_seen_past_life = True
                event_script.extend([
                    {"text": "推开门，妹妹没有像往常一样迎上来。她抱膝坐在沙发角落，浑身被冷汗浸透，一看到你就哭着扑进了你怀里。", "bg": "bg_black"},
                    {"speaker": "妹妹", "text": "『哥哥……我想起来了，我全都想起来了……在最后的时刻，那个白色的恶魔唤出了好多巨兽，有的全身布满眼睛、有的长满触手……』"},
                    {"text": "随着她颤抖的哭诉，那些被尘封的远古记忆碎片，也像尖刀一样刺入你的大脑。"},
                    {"text": "你想起了在那片崩塌的战场上，一只扭曲的巨兽死死缠住了她。你发了疯一样想去救她，却踏入了恶魔设下的陷阱。"},
                    {"text": "你想起了白色恶魔为了让你们屈服，挖出了你的双眼，强行塞进她的嘴里。你撕心裂肺的惨痛和她心碎的哀嚎，曾在虚空中久久回荡……"},
                    {"text": "可即便如此，你们依然用残破的血肉紧紧相拥，宁死不肯向大敌下跪。愤怒的恶魔最终将你们的灵魂撕碎，从云端打落，散落人间。"},
                    {"text": "在这之后，你们才转世成了孤儿院的兄妹，经历了人口买卖、被欺骗、在烂泥里打滚的无尽折磨。"},
                    {"text": "『别怕。』你死死搂住她，擦去她眼角的泪水，『这一次，我绝不会让他碰到你一根头发。』"},
                    {"text": "命运的纽带让你们重聚，终末的使命已无法逃避。你们依偎在一起，珍惜着这最后的时光。"}
                ])
                state.visited_today = True
                state.save_to_db()
                return {"success": True, "can_enter": True, "event_script": event_script, "state": state.to_dict()}

            # C. 第六天 (days_in_tier == 5)：白衣恶魔初现，触发倒计时
            # (days == 3 搬入公寓，4 是第二天，5 正好是入住公寓的第三天)
            elif days == 5 and not getattr(state, 'has_seen_white_demon', False):
                state.has_seen_white_demon = True
                state.doomsday_active = True
                state.doomsday_days_left = 17
                event_script.extend([
                    {"text": "你刚下班推开家门，妹妹就焦急地扑了上来，脸色苍白得吓人。", "bg": "bg_apartment"},
                    {"speaker": "妹妹", "text": "『哥哥……我下午做了个梦。这次不是那些奇形怪状的东西追我了……』"},
                    {"text": "她颤抖着抓紧你的衣角：『我清楚地看到，一个苍白赤裸的男人，头上长着角，站在我们这座城市的最高处，冷漠地俯瞰着受苦的人们。』"},
                    {"speaker": "妹妹", "text": "『他突然转过头，死死盯着我看……他的眼睛里冒着幽蓝色的光，就像……就像猎手终于锁定了猎物一样。我好害怕……』"},
                    {"text": "你心疼地搂住她，不停地亲吻她的额头，发誓就算拼了这条命，也不会让任何人再伤害你们的生活。"},
                    {"text": "你们心贴着心紧紧搂在一起，感受着彼此微弱却真实的呼吸。就在这时——\n你的意识突然下坠！仿佛瞬间被拉入到她的梦境里！"},
                    {"text": "你清晰地感受到了那个苍白男人如实质般刺穿空间的激光视线。你猛地扭头，远远与他四目相对！"},
                    {"text": "一种强烈的、源自灵魂深处的直觉驱散了你的侥幸：他找到你们了。剩下的时间不多了。"},
                    {"text": "【系统提示】：命运的倒计时已开启。你们的灵魂完成了深度融合，能够进入彼此的梦境。从今以后的梦魇里，妹妹都将作为队友与你并肩作战！"}
                ])
                state.visited_today = True
                state.save_to_db()
                return {"success": True, "can_enter": True, "event_script": event_script, "state": state.to_dict()}

            # D. 日常进入夜晚的文案差分
            else:
                days_left = getattr(state, 'doomsday_days_left', 17)
                if getattr(state, 'doomsday_active', False) and days_left <= 3:
                    event_script.append({"text": f"夜幕降临。距离宿命的清算只剩最后 {days_left} 天。你推开门，紧紧抱住迎上来的妹妹，反复感受着这最后的时光，每天都在做好迎战的心理准备。", "bg": "bg_black"})
                else:
                    event_script.append({"text": "夜幕降临，你拖着疲惫的身躯回到了属于你们的公寓。", "bg": "bg_black"})
                    event_script.append({"text": "你掏出钥匙推开门。温暖的灯光里，妹妹穿着宽大的睡衣蜷缩在沙发上，像一只等主人的小猫一样扑进了你怀里。"})
                    
                state.visited_today = True
                state.save_to_db()
                return {"success": True, "can_enter": True, "event_script": event_script, "state": state.to_dict()}
    except Exception as e:
        return {"success": False, "error": str(e)}

@app.post("/api/get_night_data")
def get_night_data(req: GameRequest):
    try:
        import random
        state = GameState(user_id=req.user_id)
        # 根据层级抽3个聊天选项
        if state.current_tier == 1: pool = CHAT_OPTIONS_TIER_1
        elif state.current_tier == 2: pool = CHAT_OPTIONS_TIER_2
        else: pool = CHAT_OPTIONS_TIER_3
        options = random.sample(pool, min(3, len(pool)))
        
        return {"success": True, "options": options, "state": state.to_dict()}
    except Exception as e:
        import traceback
        traceback.print_exc()
        return {"success": False, "error": str(e)}

@app.post("/api/get_night_hint")
def get_night_hint(req: GameRequest):
    try:
        import random
        state = GameState(user_id=req.user_id)
        if state.current_tier == 1:
            pool = CHAT_OPTIONS_TIER_1
        elif state.current_tier == 2:
            pool = CHAT_OPTIONS_TIER_2
        else:
            pool = CHAT_OPTIONS_TIER_3

        if not pool:
            return {"success": False, "error": "当前层级没有可用提示。"}
        return {"success": True, "hint": random.choice(pool)}
    except Exception as e:
        return {"success": False, "error": str(e)}

@app.post("/api/send_chat")
def send_chat(req: ChatRequest):
    try:
        state = GameState(user_id=req.user_id)
        if state.night_ap <= 0:
            return {"success": False, "error": "精力不足，该休息了。"}
        xp_gained = 0
        leveled_up = False
        
        # 1. 先预先扣除 AP
        state.consume_night_ap(1)
            
        # 2. 接收第三个参数 is_error
        attitude, reply, is_error = dialogue.generate_reply_and_attitude(req.user_text, state, topic_name="日常闲聊")
        
        # 3. 根据是否报错进行分支处理
        if is_error:
            state.night_ap += 1 # 退还 AP
            energy_change = 0
            narrative = ">> 也许是下午的工作太让人窒息，她靠在你肩头，疲惫得没能说出一句话。你不忍心吵醒她。（连接超时，已退还精力）"
        else:
            ATTITUDE_ENERGY_MAP = {"happy": 10, "neutral": 0, "unhappy": -5}
            energy_change = ATTITUDE_ENERGY_MAP.get(attitude, 5)
            if energy_change >= 0:
                eq_val = state.get_effective_stats().get("eq", 10)
                eq_bonus = max(0, eq_val - 10)
                energy_change += eq_bonus
                
            if attitude == "happy":
                xp_gained = 2
                leveled_up = state.gain_xp(xp_gained)  # 增加 2 点经验
                narrative = ">> 看到她眼底闪烁的笑意，你的心中涌起一股暖流，白天打工积攒的疲惫消散了些许。"            
            elif attitude == "unhappy":
                narrative = ">> 她的抗拒与不安让你的心猛地一沉，一种深邃的无力感在心头蔓延……"
            else:
                narrative = ""

            # 只有没报错，才去存入潜意识记忆
            import memory
            memory.add_memory_async(req.user_text, reply, "日常闲聊", {"energy_change": energy_change, "healing_gained": 0}, state.day, state)
            if state.night_ap <= 0:
                memory.generate_nightly_buff_async(state.today_chat_history.copy(), state.user_id)
                narrative += "\n\n✨ [羁绊共鸣] 随着夜色加深，你们的交谈渐渐平息。某种温暖的力量留在了你的心底...(新状态将在明天清晨生效)"

        # 4. 无论是否报错，都要结账、写入历史并存盘
        state.energy = min(200, max(0, state.energy + energy_change))
        state.today_chat_history.append({"user": req.user_text, "miaomiao": reply})
        state.save_to_db()
        
        return {
            "success": True, 
            "reply": reply, 
            "attitude": attitude, 
            "energy_change": energy_change, 
            "xp_gained": xp_gained,       # 👈 新增
            "leveled_up": leveled_up,
            "current_energy": state.energy,
            "narrative": narrative,
            "state": state.to_dict()
        }
    except Exception as e:
        return {"success": False, "error": str(e)}

@app.post("/api/get_gift_data")
def get_gift_data(req: GameRequest):
    try:
        state = GameState(user_id=req.user_id)
        inv_details = []
        for item_key in state.inventory:
            item = get_any_item(item_key)
            if item: 
                item_info = item.copy()
                item_info['key'] = item_key 
                inv_details.append(item_info)
        return {"success": True, "inventory": inv_details}
    except Exception as e:
        return {"success": False, "error": str(e)}

@app.post("/api/send_gift")
def send_gift(req: GiftRequest):
    try:
        state = GameState(user_id=req.user_id)
        if state.night_ap <= 0:
            return {"success": False, "error": "精力不足，该休息了。"}
        if req.item_name not in state.inventory:
            return {"success": False, "error": "物品不在背包中。"}
            
        state.consume_night_ap(1)
        item = get_any_item(req.item_name)
        
        import dialogue
        attitude, reply, is_error = dialogue.generate_reply_and_attitude(
            req.user_text, state, item_desc=item['desc'], topic_name=item['name']
        )
        
        # 初始化所有默认值
        healing_gained = 0
        base_energy = 0
        item_energy = 0
        total_energy = 0
        narrative = ""
        event_script = []
        is_game_cleared = False
        xp_gained = 0
        leveled_up = False
        
        if is_error:
            # 💡 发生错误：退还 AP，不扣物品
            state.night_ap += 1
            narrative = ">> 昏暗的灯光下，她看着你手里的东西，似乎陷入了某种失神的深渊，久久没有回应。你叹了口气，暂时将其收起。（模型响应异常，未消耗精力与礼物）"
        else:
            # 💡 正常结算：扣除物品，计算治愈度
            state.inventory.remove(req.item_name)
            
            TIER_COMPLEX_MAP = {1: "survival", 2: "abandonment", 3: "doomsday"}
            target_complex = TIER_COMPLEX_MAP.get(state.current_tier)
            if item.get('target_complex') == target_complex:
                healing_gained = item.get('healing_value', 0)
                state.healing_tiers[state.current_tier] += healing_gained
                
            ATTITUDE_ENERGY_MAP = {"happy": 10, "neutral": 0, "unhappy": -5}
            base_energy = ATTITUDE_ENERGY_MAP.get(attitude, 5)
            item_energy = item.get('energy_bonus', 0)
            total_energy = base_energy + item_energy


            if total_energy >= 0:
                eq_val = state.get_effective_stats().get("eq", 10)
                eq_bonus = max(0, eq_val - 10)
                total_energy += eq_bonus

            if attitude == "happy":
                xp_gained = 2
                leveled_up = state.gain_xp(xp_gained)
                
            if total_energy > 0:
                narrative = ">> 看着她捧着礼物时珍视的样子，你的心中涌起一股暖流，在这个冰冷的世界里感受到了一丝真实的慰藉。"
            elif total_energy < 0:
                narrative = ">> 这件物品似乎让她想起了痛苦的往事，看着她颤抖的样子，你感到无比心疼……"
        
            # 升阶剧本判定
            if state.healing_tiers[state.current_tier] >= 100:
                if state.current_tier == 1:
                    state.current_tier = 2
                    state.days_in_tier = 0  # 👈 重要：重置天数，准备触发明天的医院剧情
                    event_script = [
                        # (这里保留你原来 Tier 1 觉醒预知的剧情，不变)
                        {"text": "在幽暗的红蓝灯光下，她轻轻靠在你的肩膀上。你感觉到，她身体里那种紧绷的、对生存的恐慌，似乎在这一刻悄然融化了。", "bg": "bg_cinema"},
                        {"speaker": "淼淼", "text": "『亲爱的……以后别再为了我那么拼命赚钱了，我不想看你每天带着一身伤回来。』"},
                        {"speaker": "淼淼", "text": "『其实我一直觉得……我们是不是以前就认识？每次你靠近我，我都觉得好熟悉。我来这里之前，到底是谁？』"},
                        {"text": "话音未落，她痛苦地捂住脑袋，脸色变得惨白，身体蜷缩起来。"},
                        {"speaker": "淼淼", "text": "『好晕……头好痛……算了，我不想了……我什么都不想了。只要现在有你陪着我就好。』"},
                        {"text": "就在她卸下防备、试着向你敞开心扉，却又被记忆的荆棘刺伤而瑟缩的瞬间——\n你感受到了一种极其微妙的灵魂共振。就像是幽暗的水底亮起了一束微光。"},
                        {"text": "因为她对你产生的一丝纯粹信任，你们残缺的灵魂完成了一次隐秘的缝合。你找回了一份曾属于你们的本能。", "sysMsg": "🔓 【能力觉醒】：你获得了『预知之眼』！"}
                    ]
                    state.unlocked_precog = True
                    
                elif state.current_tier == 2:
                    state.current_tier = 3
                    state.days_in_tier = 0  # 👈 重要：重置天数，准备触发倒计时出院
                    event_script = [
                        {"text": "在病房苍白的灯光下，她紧紧握着你带来的旧物，痛苦地捂住头，似乎在深渊中抓住了一根发光的丝线。", "bg": "bg_hospital"},
                        {"speaker": "淼淼", "text": "『我想起来了……哥哥，我全想起来了！那个把我们分开的坏女人，还有你为了保护我被打出的血……』"},
                        {"speaker": "妹妹", "text": "『他们说你不要我了，我心痛到差点死掉……哥哥，是你吗？你终于找到我了对不对？』"},
                        {"text": "随着记忆的闸门轰然打开，她身上的高热奇迹般地开始消退。血脉的重新链接，让你们的灵魂彻底交融。"},
                        {"text": "你紧紧抱住她，承诺等她病好出院，就带她去你早就准备好的新公寓，再也不分开。她趴在你怀里，开心地流着眼泪重重点头。"},
                        {"text": "与此同时，这座城市里那些凡人肮脏、隐秘的念头，开始像潮水般涌入你的脑海。", "sysMsg": "🔓 【能力觉醒】：你获得了『他心通』！"}
                    ]
                    state.unlocked_telepathy = True
                elif state.current_tier == 3:
                    # 第三层治愈不再弹强制过场，而是静默解锁真光翼技能
                    if not getattr(state, 'unlocked_true_wings', False):
                        state.unlocked_true_wings = True
                        narrative += "\n\n✨ 【灵魂补完】随着心结的彻底解开，你们的灵魂共鸣达到了极致！你感觉背后隐约有温热的光芒涌动。（你觉醒了完美的『神圣光翼』，将在终局之战发挥强大作用！）"

            # 正常才去生成记忆
            import memory
            memory.add_memory_async(req.user_text, reply, item['name'], {"energy_change": total_energy, "healing_gained": healing_gained}, state.day, state)
            if state.night_ap <= 0:
                memory.generate_nightly_buff_async(state.today_chat_history.copy(), state.user_id)
                narrative += "\n\n✨ [羁绊共鸣] 看着她的睡颜，某种温暖的力量留在了你的心底...(新状态将在明天清晨生效)"
                
        # 无论是否报错，统一收尾
        state.energy = min(200, max(0, state.energy + total_energy))
        full_user_input = f"（展示了{item['name']}）{req.user_text}"
        state.today_chat_history.append({"user": full_user_input, "miaomiao": reply})
        state.save_to_db()
        
        return {
            "success": True, 
            "reply": reply, 
            "attitude": attitude, 
            "energy_change": total_energy, 
            "base_energy": base_energy,    
            "item_energy": item_energy,    
            "healing_gained": healing_gained,
            "current_energy": state.energy, 
            "current_healing": state.healing_tiers[state.current_tier], 
            "narrative": narrative,
            "xp_gained": xp_gained,     
            "leveled_up": leveled_up,
            "event_script": event_script,
            "is_game_cleared": is_game_cleared,
            "state": state.to_dict()
        }
    except Exception as e:
        return {"success": False, "error": str(e)}
    
@app.post("/api/show_wound")
def show_wound(req: ShowWoundRequest):
    try:
        state = GameState(user_id=req.user_id)
        if state.night_ap <= 0:
            return {"success": False, "error": "精力不足，该休息了。"}
        if req.wound_id not in state.wounds:
            return {"success": False, "error": "该伤口不存在或已痊愈。"}
            
        state.consume_night_ap(1)
        
        from wound_data import WOUND_DB
        base_w_id = req.wound_id.split('#')[0] 
        w_info = WOUND_DB[base_w_id]
        
        item_desc_pseudo = f"一个触目惊心的伤口/状态：【{w_info['name']}】({w_info['desc']})"
        full_user_input = f"（向你展示了身上的伤口：{w_info['name']}）{req.user_text}"
        
        import dialogue
        attitude, reply, is_error = dialogue.generate_reply_and_attitude(
            req.user_text, state, item_desc=item_desc_pseudo, topic_name=w_info['name']
        )
        
        # 初始化
        base_energy = 0
        heal_amount = 0
        is_healed = False
        narrative = ""
        xp_gained = 0
        leveled_up = False

        if is_error:
            state.night_ap += 1 # 发生错误，退还 AP
            narrative = ">> 看到那些刺目的伤痕，她心疼得浑身发抖，死死咬着嘴唇，眼泪无声地落下，一句话也说不出来。（模型响应异常，已退还精力）"
        else:
            ATTITUDE_ENERGY_MAP = {"happy": 10, "neutral": 0, "unhappy": -5}
            base_energy = ATTITUDE_ENERGY_MAP.get(attitude, 5)
            if base_energy >= 0:
                eq_val = state.get_effective_stats().get("eq", 10)
                eq_bonus = max(0, eq_val - 10)
                base_energy += eq_bonus
            
            if attitude == "happy":
                xp_gained = 2
                leveled_up = state.gain_xp(xp_gained)
                
            heal_amount = 15 # 固定恢复 15 点伤口进度
            state.wounds[req.wound_id] += heal_amount
            
            if state.wounds[req.wound_id] >= w_info['max_healing']:
                del state.wounds[req.wound_id]
                is_healed = True
                
            narrative = f">> 看着她为你小心翼翼包扎、心疼落泪的样子，你的伤痛得到了极大的缓解。(伤口治愈进度 +{heal_amount})"
            if is_healed:
                narrative += f"\n✨ 恭喜！在她的细心照料下，你的【{w_info['name']}】彻底痊愈了！相关属性惩罚已解除。"

            import memory
            memory.add_memory_async(req.user_text, reply, w_info['name'], {"energy_change": base_energy, "healing_gained": 0}, state.day, state)
            if state.night_ap <= 0:
                memory.generate_nightly_buff_async(state.today_chat_history.copy(), state.user_id)
                narrative += "\n\n✨ [羁绊共鸣] 她的心疼与安抚化作了某种温暖的力量...(新状态将在明天清晨生效)"

        # 统一收尾
        state.energy = min(200, max(0, state.energy + base_energy))
        state.today_chat_history.append({"user": full_user_input, "miaomiao": reply})
        state.save_to_db()
        
        return {
            "success": True, 
            "reply": reply, 
            "attitude": attitude if not is_error else "unhappy", 
            "energy_change": base_energy,
            "current_energy": state.energy,
            "xp_gained": xp_gained,   
            "leveled_up": leveled_up,
            "narrative": narrative,
            "is_healed": is_healed,
            "state": state.to_dict()
        }
    except Exception as e:
        return {"success": False, "error": str(e)}
    
@app.post("/api/eat_together")
def eat_together(req: EatTogetherRequest):
    try:
        state = GameState(user_id=req.user_id)
        if state.night_ap <= 0:
            return {"success": False, "error": "精力不足。"}
        
        from food_data import FOOD_DB
        if req.food_id not in state.inventory or req.food_id not in FOOD_DB:
            return {"success": False, "error": "物品丢失。"}
            
        food = FOOD_DB[req.food_id]
        state.consume_night_ap(1)
        
        item_desc_pseudo = f"一份食物：【{food['name']}】({food['desc']})"
        full_user_input = f"（和你一起分享了【{food['name']}】）{req.user_text}"
        
        import dialogue
        attitude, reply, is_error = dialogue.generate_reply_and_attitude(
            req.user_text, state, item_desc=item_desc_pseudo, topic_name=food['name']
        )
        
        # 初始化
        base_energy = 0
        recovered = 0
        narrative = ""
        xp_gained = 0
        leveled_up = False

        if is_error:
            # 💡 发生错误：退还 AP，不吃食物，不恢复饥饿
            state.night_ap += 1
            narrative = ">> 她实在太累了，连张开嘴的力气都没有，就这样靠在你怀里安静地闭着眼。你小心翼翼地收起了食物。（模型连接超时，未消耗精力与食物）"
        else:
            # 💡 正常结算：此时才从背包扣除食物
            state.inventory.remove(req.food_id)
            recovered = food["hunger_value"] * 2
            state.hunger = min(state.get_max_hunger(), state.hunger + recovered)
            
            ATTITUDE_ENERGY_MAP = {"happy": 10, "neutral": 0, "unhappy": -5}
            base_energy = ATTITUDE_ENERGY_MAP.get(attitude, 5)
            if base_energy >= 0:
                eq_val = state.get_effective_stats().get("eq", 10)
                eq_bonus = max(0, eq_val - 10)
                base_energy += eq_bonus

            if attitude == "happy":
                xp_gained = 2
                leveled_up = state.gain_xp(xp_gained)
                
            narrative = f">> 在这个冰冷的夜里，你们分食了这份食物。她满足的笑容让你觉得一切辛苦都值得了。(饥饿值双倍恢复: +{recovered})"
            
            import memory
            memory.add_memory_async(req.user_text, reply, food['name'], {"energy_change": base_energy, "healing_gained": 0}, state.day, state)
            if state.night_ap <= 0:
                memory.generate_nightly_buff_async(state.today_chat_history.copy(), state.user_id)
                narrative += "\n\n✨ [羁绊共鸣] 一顿饱餐过后，某种温暖的力量留在了心底...(新状态将在明天清晨生效)"

        # 统一收尾
        state.energy = min(200, max(0, state.energy + base_energy))
        state.today_chat_history.append({"user": full_user_input, "miaomiao": reply})
        state.save_to_db()
        
        return {
            "success": True, 
            "reply": reply, 
            "attitude": attitude,
            "energy_change": base_energy,
            "xp_gained": xp_gained,   
            "leveled_up": leveled_up,
            "hunger_recovered": recovered, 
            "current_energy": state.energy,
            "narrative": narrative,
            "state": state.to_dict()
        }
    except Exception as e:
        return {"success": False, "error": str(e)}

@app.post("/api/end_night")
def end_night(req: EndNightRequest):
    try:
        state = GameState(user_id=req.user_id)
        is_apartment = (state.current_tier == 3)
        char_name = "妹妹" if is_apartment else "淼淼"
        
        if req.is_passive:
            exit_text = f"夜深了，{char_name}靠在你的肩膀上沉沉睡去。你不忍心打扰她，轻轻为她盖好被子。" if is_apartment else f"夜深了，{char_name}靠在你的肩膀上沉沉睡去。你不忍心再打扰她，悄悄离开了包厢。"
        else:
            exit_text = "你摸了摸她的头，起身去窗边吹了吹冷风。" if is_apartment else "你摸了摸她的头，转身没入城市的黑夜。"
            
        event_script = [{"text": exit_text, "bg": "bg_black"}]
        
        # 调用统一的过夜结算
        res = generate_overnight_script(state)
        event_script.extend(res["event_script"])
        
        if res.get("is_combat"):
            state.save_to_db()
            return {"success": True, "is_combat": True, "event_script": event_script, "skills": res["skills"], "state": state.to_dict()}
            
        is_alive = state.new_day()
        if not is_alive: state.clear_save()
        return {"success": True, "is_combat": False, "is_alive": is_alive, "event_script": event_script, "state": state.to_dict()}
    except Exception as e:
        return {"success": False, "error": str(e)}
    
@app.post("/api/combat_action")
def combat_action(req: CombatActionRequest):
    try:
        import random
        state = GameState(user_id=req.user_id)
        if not getattr(state, 'combat_state', None):
            return {"success": False, "error": "当前不在战斗中或状态已失效。请刷新页面。"}
            
        combat = state.combat_state
        logs = []
        
        # 👇 核心修复：提前声明一个空的 win_msg 兜底！
        win_msg = "" 
        
        # 🌟 新增：手动提前结束回合
        if req.skill_id == "end_turn":
            combat["player_ap"] = 0
            logs.append("\n⏩ 你放弃了剩余的行动机会，结束回合。")
            state.save_to_db()
            return {"success": True, "status": "ongoing", "logs": logs, "reward_msg": "", "state": state.to_dict()}

        # 🌟 技能结算
        from skill_data import SKILLS
        skill = SKILLS.get(req.skill_id)
        if not skill: return {"success": False, "error": "未知技能。"}
        if combat["player_ap"] < skill["ap_cost"]: return {"success": False, "error": "行动点(AP)不足。"}
        
        combat["player_ap"] -= skill["ap_cost"]
        
        if skill["type"] == "damage":
            combat["enemy_hp"] -= skill["value"]
            logs.append(f">> 你释放了【{skill['name']}】，对梦魇造成了 {skill['value']} 点伤害！")
        elif skill["type"] == "dodge":
            combat["player_dodge"] = True
            logs.append(f">> 你使用了【{skill['name']}】，进入了绝对闪避状态！")
        elif skill["type"] == "heal":
            heal_amt = skill["value"]
            combat["player_hp"] = min(combat["player_max_hp"], combat["player_hp"] + heal_amt)
            logs.append(f">> 你使用了【{skill['name']}】，恢复了 {heal_amt} 点战斗心力。")
        elif skill["type"] == "damage_and_stun":
            combat["enemy_hp"] -= skill["value"]
            combat["enemy_stunned"] = True
            logs.append(f">> 你释放了【{skill['name']}】，造成了 {skill['value']} 点伤害并使其眩晕！")
            
        # 🌟 判定胜利 (仅在玩家回合发生)
        if combat["enemy_hp"] <= 0:
            enemy_id = combat.get("enemy_id", "")
            
            # 👇 拦截：如果是最终BOSS，跳过普通结算，进入史诗胜利剧情
            if enemy_id == "final_boss":
                state.is_victory = True
                event_script = [
                    {"text": "巨镰在神圣的高温中崩解，发出一声震碎长空的哀鸣。那个自诩为神的苍白男人迟缓地垂下视线，看着胸口被光芒灼穿的洞口，眼中第一次露出了属于凡物的迷惘。", "bg": "bg_black"},
                    {"text": "失去造物主庇护的畸变恶兽发出了哀鸣。它们那由贪婪与浊血拼凑的躯体迅速干瘪，像暴露在烈日下的腐肉般，大片大片地剥落、消散。"},
                    {"text": "她飘然上前，悲悯而冷酷地剖开了那颗苍白的头颅，双手捧出了那颗曾被窃取、如今依旧光彩照人的『珍珠』。"},
                    {"text": "当珍珠的辉光照亮你们的面庞，过往每一道伤疤带来的战栗，都在此刻凝结为极致的共鸣。你们的羽翼相融，铸成了一尊分开昼夜的光刃。"},
                    {"text": "巨剑以绝对的静默与决绝，向着下方的浊世缓缓斩下..."},
                    {"text": "大地沸腾了，整座钢铁丛林被生生劈开一道深不见底的峡谷。苍白的尸体，连同那些无数榨取他人骨血的眷属，在绝望的尖叫中，死死抓着彼此，坠入那道深不见底的裂隙。"},
                    {"text": "你们吐出一句古老的真言，崩裂的地层如巨兽的双颚般咬合，将一切罪业彻底咀嚼、掩埋。"},
                    {"text": "铅灰色的假天裂开了。那层囚禁了人类无数个世纪的蛋壳终于剥落，久违的金色光芒倾泻在你们轻盈的灵魂上。"},
                    {"text": "『哥哥，梦醒了。』她牵起你的手，泪水化作晶莹的碎片。"},
                    {"text": "带着那颗被找回的珍珠，你们相拥着穿透了最后一层碎裂的大气，向着铁幕穹顶外的界域飞去。"},
                    {"text": "就像两枚流浪的符文，终于嵌回了它们所属的金色器皿中。你们回到了那个不再有匮乏与掠夺、名为『充满』的永恒之境。"}
                ]
                state.combat_state = None
                state.save_to_db()
                return {"success": True, "status": "win", "is_final_resolution": True, "event_script": event_script, "state": state.to_dict()}
                
            # 普通怪物的胜利结算
            energy_reward = 20 * state.current_tier
            state.energy = min(state.max_energy, state.energy + energy_reward)
            win_msg = f"🎉 梦魇崩塌了！你战胜了潜意识中的恐惧。\n🩸 心力恢复 {energy_reward} 点！"
            logs.append(win_msg)
            state.combat_state = None # 打完清空战斗状态
            state.save_to_db()
            return {"success": True, "status": "win", "logs": logs, "reward_msg": win_msg, "state": state.to_dict()}
            
        state.save_to_db()
        # 👇 现在这里的 win_msg 如果怪物没死，就会安全地返回空字符串 ""
        return {"success": True, "status": "ongoing", "logs": logs, "reward_msg": win_msg, "state": state.to_dict()}
    except Exception as e:
        import traceback
        traceback.print_exc()
        return {"success": False, "error": str(e)}
    
@app.post("/api/enemy_turn")
def enemy_turn(req: GameRequest):
    """专属的敌方回合处理接口"""
    try:
        import random
        state = GameState(user_id=req.user_id)
        if not getattr(state, 'combat_state', None):
            return {"success": False, "error": "当前不在战斗中。"}
            
        combat = state.combat_state
        logs = []
        
        logs.append("\n⚠️ ======================")
        logs.append(f"⚠️ 敌方回合：【{combat['enemy_name']}】行动！")
        
        if combat["enemy_stunned"]:
            logs.append(f"💫 【{combat['enemy_name']}】处于眩晕中，无法行动！")
            combat["enemy_stunned"] = False 
        else:
            if combat["player_dodge"]:
                logs.append(f"💨 【{combat['enemy_name']}】向你扑来，但被你完美闪避了！")
            else:
                dmg = combat["enemy_atk"]
                combat["player_hp"] -= dmg  
                logs.append(f"🩸 【{combat['enemy_name']}】对你发起了猛烈攻击！你损失了 {dmg} 点战斗心力！")
                
        # 怪物打完，恢复玩家 AP 并累加剩余 AP
        combat["player_dodge"] = False
        karma = getattr(state, 'karma', 50)
        
        # 根据人品计算本回合新凝聚的 AP
        ap_recovery = max(1, min(10, int(karma / 20) + 1))
        
        # 👇 核心：把剩下的 AP 和新恢复的 AP 加起来，最高允许囤积 10 点！
        current_ap = combat.get("player_ap", 0)
        combat["player_ap"] = min(10, current_ap + ap_recovery)
        
        logs.append("⚠️ ======================")
        logs.append(f"🔄 你的回合开始。凝聚了 {combat['player_ap']} 点行动力(AP)。")
        
        # 🌟 判定失败
        status = "ongoing"
        lose_msg = ""
        if combat["player_hp"] <= 0:
            combat["player_hp"] = 0
            enemy_id = combat.get("enemy_id", "")
            
            # 👇 拦截：如果是最终BOSS，跳过普通受伤结算，进入史诗战败剧情
            if enemy_id == "final_boss":
                state.is_defeat = True
                event_script = [
                    {"text": "光翼熄灭了。剧痛如冰冷的铁锥贯穿了你的胸膛，你重重砸在恶兽布满尖刺的背上，再也无力举起手中的剑刃。", "bg": "bg_black"},
                    {"text": "苍白的造物主垂眸看着你们，故作悲悯的脸上纠缠着一种病态的狂喜——那是窃贼又一次将主人踩碎在脚底时，压抑了千万年的嫉恨与满足。"},
                    {"text": "张牙舞爪的巨镰挥下，生生锯断了你的四肢。他将蠕动的毒虫与滚烫的铁棘碾入你的血肉，像品尝甘露般，贪婪地咀嚼着剧痛散发的绝望。"},
                    {"text": "随后，他拽开妹妹的下颌，将你溃烂的碎肉强行塞入她的唇齿。"},
                    {"text": "你肉身被撕裂的每一寸痛楚，都在她心头化作万剑穿刺的凌迟，疼得她发出呕血的凄厉哀鸣。"},
                    {"speaker": "白色恶魔", "text": "『多可悲的羁绊啊……』恶魔居高临下地狞笑着，声音里透着令人作呕的恩赐，『切断它吧。只要你们低头，向我美好的创造称臣，我便准许你们在我的王座下，做这财富的拥有者。』"},
                    {"text": "你咳出混着内脏碎块的黑血，死死咬着牙，用尽最后的力气将一口鄙夷的血沫，啐在他白色的脚背上。"},
                    {"text": "妹妹疼得蜷缩成一团，却在颤抖中爆发出撕裂黑暗的泣血咆哮：『哪怕要失败一万次才能打败你……我也绝不向伪神称臣。绝不松开他的手！』"},
                    {"text": "恶魔眼角微微抽搐，伪善的面具终于被这无法折辱的神性彻底撕裂。镰锋化作狂怒的幽蓝风暴，将你们的残躯绞成了漫天飞舞的腥红血雾。"},
                    {"text": "碎肉如一场凄凉的红雨，无声地洒向下方那座麻木的钢铁牢笼。然而，在造物主那双浊眼无法窥探的死角——"},
                    {"text": "两点极微、却纯粹到无法被毁坏的灵魂明点，在死亡之雾的包裹中，艰难而固执地向着彼此靠近。"},
                    {"text": "带着绝不妥协的誓言，它们紧紧依偎着，再一次坠入这黑暗的浊世之海。"}
                ]
                state.combat_state = None
                state.save_to_db()
                return {"success": True, "status": "lose", "is_final_resolution": True, "event_script": event_script, "state": state.to_dict()}

            # 普通怪物的失败结算
            penalty_energy = 30
            state.energy = max(0, state.energy - penalty_energy)
            
            from wound_data import WOUND_DB
            possible_wounds = [
                w_id for w_id, w_data in WOUND_DB.items() 
                if w_id not in state.wounds 
                and not w_id.startswith("w_health_starve")
                and not w_id.startswith("w_withdraw_")
            ]
            wound_msg = ""
            if possible_wounds:
                new_wound = random.choice(possible_wounds)
                state.wounds[new_wound] = 0 
                w_info = WOUND_DB[new_wound]
                wound_msg = f"\n💥 梦魇撕裂了你的精神，你留下了可怖的伤口：【{w_info['name']}】！"
                
            lose_msg = f"💀 你的精神濒临崩溃……你被梦魇击溃了！{wound_msg}\n🩸 受到反噬，心力损失 {penalty_energy} 点！"
            logs.append(lose_msg)
            status = "lose"
            state.combat_state = None # 失败后也清空战斗状态

        state.save_to_db()
        return {"success": True, "status": status, "logs": logs, "penalty_msg": lose_msg, "state": state.to_dict()}
    except Exception as e:
        return {"success": False, "error": str(e)}
    
@app.post("/api/finish_tutorial")
def finish_tutorial(req: GameRequest):
    try:
        state = GameState(user_id=req.user_id)
        
        # 1. 强制设定教程结束后的状态
        state.day = 1
        state.money = 200 
        state.energy = 40 
        state.healing_tiers[1] = 10
        state.is_tutorial_night = True
        state.visited_today = True
        state.night_ap = 5
        if not hasattr(state, 'today_chat_history'):
            state.today_chat_history = []
            
        state.today_chat_history.extend([
            {"user": "那个……我是看了名片找过来的。你叫淼淼，对吗？", "miaomiao": "嗯……我是。你看起来好像受了很重的伤，快坐下歇歇吧。"},
            {"user": "你在这里上班……每天要赚多少钱才够？", "miaomiao": "你和其他客人一样，也是来打听这个的吗？我才没有穷到要别人可怜..."},
            {"user": "（送出【一只毛绒小熊】）", "miaomiao": "哇……好可爱的小熊。虽然看起来笨笨的，但我好喜欢……谢谢你"}
        ])         
        state.update_checkpoint() # 👈 新增：这是进入正式游戏的第一晚，打下命运的第一根锚点！
        state.save_to_db()

        # 👇 3. 开一个专用的后台慢速线程，完美避开并发爆 Socket 的 Bug！
        import threading
        # 👇 替换 finish_tutorial 里面的这个内嵌函数
        def delayed_memory_injection(user_id):
            import time
            import memory
            time.sleep(2) 
            memory.add_memory_async("那个……我是看了名片找过来的。你叫淼淼，对吗？", "嗯……我是。你看起来好像受了很重的伤，快坐下歇歇吧。", "初次相遇", {"energy_change": 10, "healing_gained": 0}, 1, GameState(user_id=user_id))
            
            time.sleep(3) 
            memory.add_memory_async("你在这里上班……每天要赚多少钱才够？", "你和其他客人一样，也是来打听这个的吗？我才没有穷到要别人可怜...", "生存与钱", {"energy_change": -10, "healing_gained": 0}, 1, GameState(user_id=user_id))
            
            time.sleep(3)
            memory.add_memory_async("（送出【一只毛绒小熊】）", "哇……好可爱的小熊。虽然看起来笨笨的，但我好喜欢……谢谢你。", "一只毛绒小熊", {"energy_change": 20, "healing_gained": 10}, 1, GameState(user_id=user_id))

        # 启动这个独立于主进程的幽灵线程
        threading.Thread(target=delayed_memory_injection, args=(req.user_id,)).start()

        return {"success": True, "state": state.to_dict()}
    except Exception as e:
        import traceback
        traceback.print_exc()
        return {"success": False, "error": str(e)}
    
@app.post("/api/poll_memories")
def poll_memories(req: GameRequest):
    try:
        state = GameState(user_id=req.user_id)
        messages = []
        if hasattr(state, 'unseen_memories') and state.unseen_memories:
            messages = state.unseen_memories.copy()
            state.unseen_memories.clear()
            # 🛑 已经删除了这里的 state.save_to_db() ！只读不写！
            
        return {"success": True, "messages": messages}
    except Exception as e:
        return {"success": False, "error": str(e)}
    
@app.post("/api/quit_job")
def quit_job(req: QuitJobRequest):
    """主动或满6步后退出当前工作圈，返回主界面"""
    try:
        state = GameState(user_id=req.user_id)
        if not state.active_job:
            return {"success": True, "state": state.to_dict()}
            
        penalty = 0
        msg = "你完成了工作配额，拖着疲惫的身体回到了主街。"
        
        # 👇 核心：中途跑路的违约金惩罚
        if state.job_step < 6:
            penalty = 50 
            state.money -= penalty
            # 允许负债，或者兜底不低于0，这里我们允许他负债，更加绝望
            msg = f"你中途放弃了工作。上司破口大骂，并从你的薪水里强行扣除了 ¥{penalty} 的违约金。"
            
        # 彻底清空正在打工的状态
        state.active_job = None
        state.job_step = 0
        state.save_to_db()
        
        return {
            "success": True, 
            "message": msg, 
            "penalty": penalty, 
            "state": state.to_dict()
        }
    except Exception as e:
        return {"success": False, "error": str(e)}
    
@app.post("/api/get_restaurant")
def get_restaurant(req: GameRequest):
    """获取餐饮店菜单与食物库存"""
    try:
        from food_data import FOOD_DB
        state = GameState(user_id=req.user_id)
        foods = [{"id": k, **v} for k, v in FOOD_DB.items()]
        
        # 👇 过滤只提取食物
        inv_details = []
        for k in state.inventory:
            item = get_any_item(k)
            if item and item.get("type") == "food":
                inv_details.append({"key": k, **item})
                
        return {"success": True, "foods": foods, "inventory": inv_details, "state": state.to_dict()}
    except Exception as e:
        return {"success": False, "error": str(e)}

@app.post("/api/buy_food")
def buy_food(req: BuyFoodRequest):
    """购买食物"""
    try:
        from food_data import FOOD_DB
        state = GameState(user_id=req.user_id)
        if req.food_id not in FOOD_DB:
            return {"success": False, "error": "食物不存在。"}
            
        food = FOOD_DB[req.food_id]
        if state.money < food["price"]:
            return {"success": False, "error": "老板敲了敲桌子：『钱不够，去一边待着。』"}
            
        state.money -= food["price"]
        state.inventory.append(req.food_id)
        state.save_to_db()
        return {"success": True, "message": f"✅ 购买了【{food['name']}】", "state": state.to_dict()}
    except Exception as e:
        return {"success": False, "error": str(e)}

@app.post("/api/use_food_day")
def use_food_day(req: UseFoodRequest):
    """白天独自进食"""
    try:
        from food_data import FOOD_DB
        state = GameState(user_id=req.user_id)
        if req.food_id not in state.inventory or req.food_id not in FOOD_DB:
            return {"success": False, "error": "背包里没有这个食物。"}
            
        food = FOOD_DB[req.food_id]
        state.inventory.remove(req.food_id)
        
        # 恢复饥饿值
        recovered = food["hunger_value"]
        state.hunger = min(state.get_max_hunger(), state.hunger + recovered)
        state.save_to_db()
        
        return {"success": True, "message": f"🍔 你独自吃下了【{food['name']}】，恢复了 {recovered} 点饥饿值。", "state": state.to_dict()}
    except Exception as e:
        return {"success": False, "error": str(e)}
    
@app.post("/api/combat_to_day")
def combat_to_day(req: GameRequest):
    try:
        state = GameState(user_id=req.user_id)
        if getattr(state, 'combat_state', None):
            state.combat_state = False 
            
        # 战斗结束后走新一天的底层数据清理（内部包含伤口死亡判定，死于伤口会在此刻返回 False）
        is_alive = state.new_day()
        if not is_alive: 
            state.clear_save()
            
        return {"success": True, "is_alive": is_alive, "state": state.to_dict()}
    except Exception as e:
        return {"success": False, "error": str(e)}
    
@app.post("/api/sync_state")
def sync_state(req: GameRequest):
    """前端专用的静默同步接口，用来捕获后台大模型延迟发放的 Buff"""
    try:
        state = GameState(user_id=req.user_id)
        return {"success": True, "state": state.to_dict()}
    except Exception as e:
        return {"success": False, "error": str(e)}
    
@app.post("/api/get_pharmacy")
def get_pharmacy(req: GameRequest):
    """获取药房货架和背包里的物品"""
    try:
        from medicine_data import MEDICINE_DB
        state = GameState(user_id=req.user_id)
        show_hidden = getattr(state, "pharmacy_hidden_unlocked", False)
        meds = []
        for key, med in MEDICINE_DB.items():
            if med.get("hidden_tier") == 2 and not show_hidden:
                continue
            meds.append({"id": key, **med})
        
        inv_details = []
        for k in state.inventory:
            item = get_any_item(k)
            # 👇 核心修复：去掉了 type == "medicine" 的限制，拿到背包里的所有东西
            if item:
                inv_details.append({"key": k, **item})
                
        return {
            "success": True,
            "meds": meds,
            "inventory": inv_details,
            "state": state.to_dict(),
            "pharmacy_hidden_unlocked": show_hidden,
            "can_unlock_hidden_medicine": can_unlock_hidden_medicine(state)
        }
    except Exception as e:
        return {"success": False, "error": str(e)}


@app.post("/api/ask_hidden_medicine")
def ask_hidden_medicine(req: GameRequest):
    """向药师打听更深层货源。满足条件时永久解锁隐藏药柜。"""
    try:
        state = GameState(user_id=req.user_id)
        if getattr(state, "pharmacy_hidden_unlocked", False):
            msg = "药师看到你后立刻起身：『*总，欢迎。常规柜台和内部货单都给您留着，今天按您熟悉的配方走吗？』"
            return {"success": True, "message": msg, "state": state.to_dict(), "unlocked": True}

        if not can_unlock_hidden_medicine(state):
            msg = "药师把库存单合上：『柜台上就是全部常规品。内部渠道只对签过长期大单的客户开放。』"
            return {"success": True, "message": msg, "state": state.to_dict(), "unlocked": False}

        state.pharmacy_hidden_unlocked = True
        state.save_to_db()
        msg = "药师重新核对了你一眼，语气立刻客气起来：『原来是*总。柜台这些是常规零售，您这边走内部货单。我现在给您上高规格批次。』"
        return {"success": True, "message": msg, "state": state.to_dict(), "unlocked": True}
    except Exception as e:
        return {"success": False, "error": str(e)}

@app.post("/api/buy_medicine")
def buy_medicine(req: BuyMedicineRequest):
    """在药店买药"""
    try:
        from medicine_data import MEDICINE_DB
        state = GameState(user_id=req.user_id)
        if req.med_id not in MEDICINE_DB:
            return {"success": False, "error": "药品不存在。"}
            
        med = MEDICINE_DB[req.med_id]
        if med.get("hidden_tier") == 2 and not getattr(state, "pharmacy_hidden_unlocked", False):
            return {"success": False, "error": "药师没有把这类货摆到台面上。"}
        if state.money < med["price"]:
            return {"success": False, "error": "药师看了一眼收款码：『余额不足，先把账补齐再拿药。』"}
            
        state.money -= med["price"]
        state.inventory.append(req.med_id)
        state.save_to_db()
        return {"success": True, "message": f"💊 购买了【{med['name']}】", "state": state.to_dict()}
    except Exception as e:
        return {"success": False, "error": str(e)}

@app.post("/api/use_medicine_day")
def use_medicine_day(req: UseMedicineRequest):
    """白天使用药品治愈随机同属性伤口"""
    try:
        import random
        from medicine_data import MEDICINE_DB
        from wound_data import WOUND_DB
        state = GameState(user_id=req.user_id)
        
        canonical_med_id = MED_KEY_ALIASES.get(req.med_id, req.med_id)
        if req.med_id not in state.inventory and canonical_med_id not in state.inventory:
            return {"success": False, "error": "背包里没有这个药品。"}
        if canonical_med_id not in MEDICINE_DB:
            return {"success": False, "error": "背包里没有这个药品。"}
            
        med = MEDICINE_DB[canonical_med_id]
        # ... 在 use_medicine_day 中找到这段 ...
        if med.get("type") == "buff_medicine":
            if req.med_id in state.inventory:
                state.inventory.remove(req.med_id)
            elif canonical_med_id in state.inventory:
                state.inventory.remove(canonical_med_id)
            
            # 增加成瘾度
            if not hasattr(state, 'addictions'): state.addictions = {}
            state.addictions[canonical_med_id] = min(100, state.addictions.get(canonical_med_id, 0) + med['addiction_rate'])
            
            # 挂载 Buff (使用来源 source 标记，方便戒断判定)
            if not hasattr(state, 'buffs'): state.buffs = {}
            stat_key = med["stat"]
            state.buffs[stat_key] = {
                "name": med['name'],
                "value": med['buff_value'],
                "duration": 1,
                "source": canonical_med_id
            }
            
            msg = f"💉 你使用了【{med['name']}】。药效开始起作用。(成瘾值 +{med['addiction_rate']})"

            # 👇 核心新增：如果身上有对应的戒断反应，立刻将其消除！
            wound_map = {
                "buff_health_1": "w_withdraw_health_energy_drink",
                "buff_intuition_1": "w_withdraw_intuition_nicotine",
                "buff_eq_1": "w_withdraw_eq_anxiolytic",
                "buff_iq_1": "w_withdraw_iq_caffeine",
                "buff_energy_1": "w_withdraw_energy_ibuprofen",
                "buff_hidden_health_1": "w_withdraw_health",
                "buff_hidden_intuition_1": "w_withdraw_intuition",
                "buff_hidden_eq_1": "w_withdraw_eq",
                "buff_hidden_iq_1": "w_withdraw_iq",
                "buff_hidden_energy_1": "w_withdraw_energy",
                "hidden_buff_health_1": "w_withdraw_health",
                "hidden_buff_intuition_1": "w_withdraw_intuition",
                "hidden_buff_eq_1": "w_withdraw_eq",
                "hidden_buff_iq_1": "w_withdraw_iq",
                "hidden_buff_energy_1": "w_withdraw_energy"
            }
            target_wound_prefix = wound_map.get(canonical_med_id)
            
            if target_wound_prefix:
                # 找出所有匹配该戒断反应的伤口ID
                wounds_to_remove = [w_id for w_id in state.wounds.keys() if w_id.startswith(target_wound_prefix)]
                if wounds_to_remove:
                    for w_id in wounds_to_remove:
                        del state.wounds[w_id]
                    # 补充吸毒特有的爽快反馈文案
                    msg += " ✨ 重新摄入药物，戒断反应的折磨瞬间烟消云散！"

            state.save_to_db()
            return {"success": True, "message": msg, "state": state.to_dict()}
        med_stat = med["stat"]
        
        # 寻找匹配该药品四维属性的伤口
        matching_wounds = []
        for unique_w_id in state.wounds.keys():
            base_w_id = unique_w_id.split('#')[0]
            w_info = WOUND_DB.get(base_w_id)
            if w_info and w_info["stat"] == med_stat:
                matching_wounds.append((unique_w_id, w_info))
                
        if not matching_wounds:
            return {"success": False, "error": f"你目前没有需要使用此药品的【{med_stat}】类创伤。"}
            
        # 扣除药品
        if req.med_id in state.inventory:
            state.inventory.remove(req.med_id)
        elif canonical_med_id in state.inventory:
            state.inventory.remove(canonical_med_id)
        
        # 随机选择一个同类伤口治疗
        target_unique_w_id, target_w_info = random.choice(matching_wounds)
        heal_amount = med["heal_amount"]
        
        state.wounds[target_unique_w_id] += heal_amount
        is_healed = False
        
        if state.wounds[target_unique_w_id] >= target_w_info['max_healing']:
            del state.wounds[target_unique_w_id]
            is_healed = True
            
        msg = f"💉 你强行注射了【{med['name']}】，伤口【{target_w_info['name']}】的治愈进度 +{heal_amount}。"
        if is_healed:
            msg += f" ✨ 药效发作，该创伤已彻底痊愈！属性惩罚解除！"
            
        state.save_to_db()
        return {"success": True, "message": msg, "state": state.to_dict()}
    except Exception as e:
        return {"success": False, "error": str(e)}