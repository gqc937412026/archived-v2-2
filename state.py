import sys
import time
import random
import copy
from item_data import ITEM_DB
from supabase_config import SUPABASE_URL, SUPABASE_KEY
from supabase import create_client

supa = create_client(SUPABASE_URL, SUPABASE_KEY)

class GameState:
    def __init__(self, user_id=None):
        # --- 核心运转轴 ---
        self.user_id = user_id
        self.day = 1
        # ❌ 删除了 self.turn 和 self.max_turns_per_day
        self.night_ap = 10           
        self.max_night_ap = 10
        self.is_miaomiao_dead = False
        self.has_seen_death_event = False
        self.location = 'cinema'    # 'cinema', 'hospital', 'apartment'
        self.days_in_tier = 1       # 记录在当前 Tier 停留的天数

        # --- 🌟 新增：RPG 四维与养成系统 ---
        self.level = 1
        self.xp = 0
        self.turn = 0
        self.stat_points = 0  # 可分配的属性点
        self.addictions = {}
        import random
        points_to_distribute = 20 - 3 # 扣除保底的3点
        a = random.randint(0, points_to_distribute)
        b = random.randint(0, points_to_distribute - a)
        c = points_to_distribute - a - b
        dist = [a + 1, b + 1, c + 1]
        random.shuffle(dist)
        
        self.stats = {
            "health": dist[0], 
            "eq": dist[1], 
            "intuition": dist[2], 
            "iq": 6
        }
        
        # 🌟 新增：工作精通值字典 (记录所有路线的熟练度)
        self.proficiencies = {
            "health": 0,
            "eq": 0,
            "intuition": 0,
        }
        
        # 🌟 新增：追踪每条工作路线当前的等级 (默认1级)
        self.job_levels = {
            "health": 1,
            "eq": 1,
            "intuition": 5,
        }
        
        self.active_job = None    # 玩家当前正在做的工作路线标识
        self.job_step = 0         # 当前做到第几步 (0-6)
        
        # 🌟 新增：状态与伤口
        self.wounds = {}          # 存放当前受到的伤口列表
        self.buffs = {}           # 存放夜间聊天带来的临时 Buff

        # --- 玩家生存属性 ---
        self.money = 20000
        self.energy = 0        # 🌟 心力上限提升至 200
        self.max_energy = 200
        self.hunger = 40         # 🌟 新增：饥饿值，受健康上限影响
        self.max_hunger = 100
        self.karma = 100
        self.combat_state = None
        # --- 神力与妹妹系统 (保持不变) ---
        self.unlocked_precog = False  
        self.unlocked_telepathy = False
        self.unlocked_wings = False     
        self.current_tier = 1       
        self.healing_tiers = {1: 10, 2: 10, 3: 10} # 🌟 调高了治愈难度

        # --- 物质与线索载体 (保持不变) ---
        self.inventory = []         
        self.today_buffer = {}       
        self.active_memories = {}    
        self.today_chat_history = [] 
        self.unseen_memories = []

        self.visited_today = False 
        self.consecutive_missed_days = 0
        self.miaomiao_hunger = 50
        self.miaomiao_max_hunger = 50
        self.miaomiao_money = 0
        self.miaomiao_debt = 75000
        self.miaomiao_today_experience = []
        self.miaomiao_settlement_day = 0
        self.miaomiao_hunger_daily_info = {}

        # --- 商店与货架系统 (保持不变) ---
        self.bought_unique_items = set()    
        self.unlocked_hidden_items = set()  
        self.shop_shelf = []   
        self.mystery_shelf = []
        # 神秘商店会话状态（按天重置）
        self.mystery_chat_last_day = 0
        self.mystery_chat_rounds_used = 0
        self.mystery_chat_active = False
        self.mystery_chat_question = ""
        self.mystery_chat_candidate_item = None
        self.mystery_chat_solved_today = False
        self.mystery_chat_exhausted_today = False
        self.mystery_consumed_items = set()
        self.mystery_chat_history = []
        self.pharmacy_hidden_unlocked = False
        self.refresh_shop()   
        # 神秘商店货架初始为空，只能通过与老板会话判定成功来上架
        self.mystery_shelf = []
        self.balance = 0.5
        self.checkpoint = {}  
        self.triggered_events = []

        self.unlocked_true_wings = False # 是否完美治愈解锁真光翼
        self.doomsday_active = False     # 是否开启了末日倒计时
        self.doomsday_days_left = 17     # 倒计时天数
        self.has_seen_white_demon = False # 是否看过白衣恶魔梦境
        self.has_seen_past_life = False   # 是否看过前世惨烈回忆
        self.is_victory = False
        self.is_defeat = False

        if user_id:
            self._load_from_db()
            
    def _get_save_dict(self):
        """内部方法：打包当前所有的纯净状态（进行深拷贝，彻底阻断指针污染！）"""
        return copy.deepcopy({
            "day": self.day, 
            "money": self.money, 
            "energy": self.energy, 
            "has_seen_death_event": getattr(self, 'has_seen_death_event', False),
            "hunger": getattr(self, 'hunger', 100), 
            "location": getattr(self, 'location', 'cinema'),
            "days_in_tier": getattr(self, 'days_in_tier', 0),
            "is_victory": getattr(self, 'is_victory', False),
            "is_defeat": getattr(self, 'is_defeat', False),
            "unlocked_true_wings": getattr(self, 'unlocked_true_wings', False),
            "doomsday_active": getattr(self, 'doomsday_active', False),
            "doomsday_days_left": getattr(self, 'doomsday_days_left', 17),
            "has_seen_white_demon": getattr(self, 'has_seen_white_demon', False),
            "has_seen_past_life": getattr(self, 'has_seen_past_life', False),
            "night_ap": self.night_ap,
            "karma": getattr(self, 'karma', 50),
            "level": getattr(self, 'level', 1),
            "addictions": getattr(self, 'addictions', {}),
            "withdraw_alerts": getattr(self, 'withdraw_alerts', []),
            "is_miaomiao_dead": getattr(self, 'is_miaomiao_dead', False),
            "turn": getattr(self, 'turn', 0),
            "xp": getattr(self, 'xp', 0),
            "stat_points": getattr(self, 'stat_points', 0),
            "stats": getattr(self, 'stats', {"health": 10, "eq": 10, "intuition": 10, "iq": 10}),
            "proficiencies": getattr(self, 'proficiencies', {}),
            "job_levels": getattr(self, 'job_levels', {"health": 1, "eq": 1, "intuition": 1, "iq": 1, "corporate": 1}),
            "active_job": getattr(self, 'active_job', None),
            "job_step": getattr(self, 'job_step', 0),
            "triggered_events": getattr(self, 'triggered_events', []),
            "combat_state": getattr(self, 'combat_state', None),
            # 👇 核心修复：伤口和 Buff 终于被正式存进数据库了！
            "wounds": getattr(self, 'wounds', {}),
            "buffs": getattr(self, 'buffs', {}),
            
            "unlocked_precog": getattr(self, 'unlocked_precog', False), 
            "unlocked_telepathy": getattr(self, 'unlocked_telepathy', False), 
            "unlocked_wings": getattr(self, 'unlocked_wings', False),
            "current_tier": self.current_tier, 
            "healing_tiers": getattr(self, 'healing_tiers', {1: 30, 2: 50, 3: 100}),
            "inventory": self.inventory, 
            "consecutive_missed_days": getattr(self, 'consecutive_missed_days', 0), 
            "miaomiao_hunger": getattr(self, 'miaomiao_hunger', 50),
            "miaomiao_max_hunger": getattr(self, 'miaomiao_max_hunger', 50),
            "miaomiao_money": getattr(self, 'miaomiao_money', 0),
            "miaomiao_debt": getattr(self, 'miaomiao_debt', 75000),
            "miaomiao_today_experience": getattr(self, 'miaomiao_today_experience', []),
            "miaomiao_settlement_day": getattr(self, 'miaomiao_settlement_day', 0),
            "miaomiao_hunger_daily_info": getattr(self, 'miaomiao_hunger_daily_info', {}),
            "is_tutorial_night": getattr(self, 'is_tutorial_night', False), 
            "visited_today": getattr(self, 'visited_today', False),
            "unseen_memories": getattr(self, 'unseen_memories', []),
            "today_chat_history": getattr(self, 'today_chat_history', []), 
            "active_memories": getattr(self, 'active_memories', {}),
            "shop_shelf": getattr(self, 'shop_shelf', []), 
            "mystery_shelf": getattr(self, 'mystery_shelf', []),
            "bought_unique_items": list(getattr(self, 'bought_unique_items', set())), 
            "unlocked_hidden_items": list(getattr(self, 'unlocked_hidden_items', set())),
            "mystery_chat_last_day": getattr(self, 'mystery_chat_last_day', 0),
            "mystery_chat_rounds_used": getattr(self, 'mystery_chat_rounds_used', 0),
            "mystery_chat_active": getattr(self, 'mystery_chat_active', False),
            "mystery_chat_question": getattr(self, 'mystery_chat_question', ""),
            "mystery_chat_candidate_item": getattr(self, 'mystery_chat_candidate_item', None),
            "mystery_chat_solved_today": getattr(self, 'mystery_chat_solved_today', False),
            "mystery_chat_exhausted_today": getattr(self, 'mystery_chat_exhausted_today', False),
            "mystery_consumed_items": list(getattr(self, 'mystery_consumed_items', set())),
            "mystery_chat_history": getattr(self, 'mystery_chat_history', []),
            "pharmacy_hidden_unlocked": getattr(self, 'pharmacy_hidden_unlocked', False)
        })

    def to_dict(self):
        """将状态转换为字典，用于返回给前端 (包含前端所需的派生属性)"""
        # 计算当前的饥饿上限 (受健康影响)
        eff_stats = self.get_effective_stats()
        calculated_max_hunger = self.get_max_hunger()
        from wound_data import WOUND_DB
        wound_details = []
        for unique_w_id, progress in self.wounds.items():
            base_w_id = unique_w_id.split('#')[0]  # 提取 '#' 前面的基础伤口名
            if base_w_id in WOUND_DB:
                w_info = WOUND_DB[base_w_id].copy()
                w_info['id'] = unique_w_id  # 把带后缀的唯一标识传给前端！前端治病时需要用它
                w_info['progress'] = progress
                wound_details.append(w_info)
        return {
            "day": self.day,
            "money": self.money,
            "energy": self.energy,
            "location": getattr(self, 'location', 'cinema'),
            "turn": getattr(self, 'turn', 0),
            "max_energy": self.max_energy,
            "hunger": getattr(self, 'hunger', 100),
            "max_hunger": calculated_max_hunger,
            "karma": getattr(self, 'karma', 50),
            "is_victory": getattr(self, 'is_victory', False),
            "is_defeat": getattr(self, 'is_defeat', False),
            "unlocked_true_wings": getattr(self, 'unlocked_true_wings', False),
            "doomsday_active": getattr(self, 'doomsday_active', False),
            "doomsday_days_left": getattr(self, 'doomsday_days_left', 17),
            "has_seen_white_demon": getattr(self, 'has_seen_white_demon', False),
            "has_seen_past_life": getattr(self, 'has_seen_past_life', False),
            "addictions": getattr(self, 'addictions', {}),
            "withdraw_alerts": getattr(self, 'withdraw_alerts', []),
            "level": getattr(self, 'level', 1),
            "xp": getattr(self, 'xp', 0),
            "next_level_xp": self.get_next_level_xp(),
            "stat_points": getattr(self, 'stat_points', 0),
            "stats": self.stats,
            "eff_stats": eff_stats,
            "buffs": getattr(self, 'buffs', {}),
            "wounds": wound_details,
            "proficiencies": getattr(self, 'proficiencies', {}),
            "combat_state": getattr(self, 'combat_state', None),
            "active_job": getattr(self, 'active_job', None),
            "job_step": getattr(self, 'job_step', 0),
            
            "night_ap": self.night_ap,
            "max_night_ap": getattr(self, 'max_night_ap', 10),
            "current_tier": self.current_tier,
            "healing": self.healing_tiers.get(self.current_tier, 0),
            "miaomiao_hunger": getattr(self, 'miaomiao_hunger', 50),
            "miaomiao_max_hunger": getattr(self, 'miaomiao_max_hunger', 50),
            "miaomiao_money": getattr(self, 'miaomiao_money', 0),
            "miaomiao_debt": getattr(self, 'miaomiao_debt', 75000),
            "unlocked_precog": getattr(self, 'unlocked_precog', False),
            "unlocked_telepathy": getattr(self, 'unlocked_telepathy', False),
            "is_tutorial_night": getattr(self, 'is_tutorial_night', False),
            "inventory": self.inventory,
            "job_levels": getattr(self, 'job_levels', {"health": 1, "eq": 1, "intuition": 1, "iq": 1, "corporate": 1}),
            "pharmacy_hidden_unlocked": getattr(self, 'pharmacy_hidden_unlocked', False)
        }

    def gain_xp(self, amount):
        """增加经验值，满额自动升级并给予属性点"""
        self.xp += amount
        leveled_up = False
        
        # 用 while 是防止跨阶跃迁（比如一次赚了 1000 经验，能连升 3 级）
        while self.xp >= self.get_next_level_xp():
            self.xp -= self.get_next_level_xp() # 扣除当前级所需经验，剩下的留给下一级
            self.level += 1
            self.stat_points += 1
            leveled_up = True
            
        return leveled_up
    
    def get_next_level_xp(self):
        base_xp = 100
        increment = 50
        return base_xp + (self.level - 1) * increment

    def gain_proficiency(self, job_id, amount):
        """增加对应工作的精通值"""
        if job_id not in self.proficiencies:
            self.proficiencies[job_id] = 0
        self.proficiencies[job_id] += amount
    
    def _load_from_db(self):
        """从 Supabase 读取存档"""
        data = supa.table("users").select("game_state, balance").eq("id", self.user_id).execute()
        if data.data:
            saved = data.data[0]
            self.balance = float(saved.get("balance", 0.5))
            
            game = saved.get("game_state") or {}
            
            if not game or "day" not in game:
                pass # 只有账号没有存档，什么都不做
            else:
                self.checkpoint = game.get("checkpoint", {}) # 👈 读取云端的锚点记录
                
                # 1. 恢复所有基础数据
                for key, value in game.items():
                    if hasattr(self, key) and key != "checkpoint":
                        setattr(self, key, value)
                
                if isinstance(getattr(self, 'wounds', None), list):
                    self.wounds = {}
                
                # 2. 修复 JSON 转换导致的类型错误
                if hasattr(self, 'healing_tiers') and isinstance(self.healing_tiers, dict):
                    self.healing_tiers = {int(k): v for k, v in self.healing_tiers.items()}
                
                if hasattr(self, 'current_tier'): self.current_tier = int(self.current_tier)
                    
                # 3. 将 JSON 的 list 洗回 Python 的 set
                if isinstance(self.bought_unique_items, list): self.bought_unique_items = set(self.bought_unique_items)
                if isinstance(self.unlocked_hidden_items, list): self.unlocked_hidden_items = set(self.unlocked_hidden_items)
                if isinstance(getattr(self, "mystery_consumed_items", None), list):
                    self.mystery_consumed_items = set(self.mystery_consumed_items)
                if not isinstance(getattr(self, "mystery_chat_history", None), list):
                    self.mystery_chat_history = []

                # 4. 兼容旧物品 key（把旧 key 映射到新 canonical key）
                try:
                    from item_data import LEGACY_TO_CANONICAL
                    mapping = LEGACY_TO_CANONICAL or {}

                    if hasattr(self, "inventory") and isinstance(self.inventory, list):
                        self.inventory = [mapping.get(k, k) for k in self.inventory]

                    if hasattr(self, "shop_shelf") and isinstance(self.shop_shelf, list):
                        self.shop_shelf = [None if k is None else mapping.get(k, k) for k in self.shop_shelf]

                    if hasattr(self, "mystery_shelf") and isinstance(self.mystery_shelf, list):
                        self.mystery_shelf = [None if k is None else mapping.get(k, k) for k in self.mystery_shelf]

                    # bought_unique_items / unlocked_hidden_items 需要一起迁移，避免 unique/hidden 逻辑失效
                    if hasattr(self, "bought_unique_items") and isinstance(self.bought_unique_items, set):
                        self.bought_unique_items = set(mapping.get(k, k) for k in self.bought_unique_items)
                    if hasattr(self, "unlocked_hidden_items") and isinstance(self.unlocked_hidden_items, set):
                        self.unlocked_hidden_items = set(mapping.get(k, k) for k in self.unlocked_hidden_items)
                except Exception:
                    pass
                    
        else:
            self.balance = 0.5
            print("🆕 新用户账号已同步。")

    def get_effective_stats(self):
        """计算扣除伤口惩罚、叠加临时 Buff 后的实际四维属性"""
        from wound_data import WOUND_DB
        eff_stats = self.stats.copy()
        
        # 1. 扣除伤口惩罚
        for unique_w_id in self.wounds:
            base_w_id = unique_w_id.split('#')[0]
            w_info = WOUND_DB.get(base_w_id)
            if w_info:
                stat_name = w_info['stat']
                eff_stats[stat_name] = eff_stats.get(stat_name, 10) - w_info['penalty']
                
        # 2. 叠加夜间 Buff 增益
        for stat_name, buff_data in self.buffs.items():
            eff_stats[stat_name] = eff_stats.get(stat_name, 10) + buff_data['value']
            
        # 3. 兜底，属性最低不能小于 1
        for k in eff_stats:
            eff_stats[k] = max(1, eff_stats[k])
            
        return eff_stats


    def save_to_db(self):
        """保存当前游戏状态到 Supabase"""
        if not self.user_id: return
        
        # 🛡️ 终极并发防御：读取数据库绝对最新状态，防止关键数据被落后的幽灵线程覆盖！
        data = supa.table("users").select("game_state").eq("id", self.user_id).execute()
        if data.data:
            latest_db = data.data[0].get("game_state") or {}
            
            # 1. 保护战斗状态：如果数据库里有战斗，但我不知道（None），说明我是旧线程！继承它！
            if latest_db.get("combat_state") is not None and self.combat_state is None:
                self.combat_state = latest_db["combat_state"]
                
            # 2. 保护打工状态
            if latest_db.get("active_job") is not None and self.active_job is None:
                self.active_job = latest_db["active_job"]
                self.job_step = latest_db.get("job_step", 0)

        game_dict = self._get_save_dict()
        
        # 💡 魔法标记：如果是系统主动要求清空战斗状态（传入了 False），则合法清空
        if self.combat_state is False:
            game_dict["combat_state"] = None
            self.combat_state = None
            
        game_dict["checkpoint"] = self.checkpoint 
        supa.table("users").update({"game_state": game_dict, "last_active": "now()"}).eq("id", self.user_id).execute()

    def update_checkpoint(self):
        """设置新的锚点（在跨天或教程结束时调用）"""
        self.checkpoint = self._get_save_dict()

    def restore_checkpoint(self):
        """核心回档逻辑：读取游戏时，强行用锚点数据覆盖当前进度"""
        if not self.checkpoint: return False
        
        # 👇 核心修复：读取存档时也要深拷贝，防止废弃的当前进度反向污染锚点！
        safe_cp = copy.deepcopy(self.checkpoint)
        
        for key, value in safe_cp.items():
            if hasattr(self, key):
                setattr(self, key, value)
                
        # 重新洗一下集合字典类型
        if hasattr(self, 'healing_tiers') and isinstance(self.healing_tiers, dict):
            self.healing_tiers = {int(k): v for k, v in self.healing_tiers.items()}
        if isinstance(self.bought_unique_items, list): self.bought_unique_items = set(self.bought_unique_items)
        if isinstance(self.unlocked_hidden_items, list): self.unlocked_hidden_items = set(self.unlocked_hidden_items)
        if isinstance(getattr(self, 'mystery_consumed_items', None), list):
            self.mystery_consumed_items = set(self.mystery_consumed_items)
        if not isinstance(getattr(self, 'mystery_chat_history', None), list):
            self.mystery_chat_history = []
        
        self.save_to_db() 
        return True
            

    def consume_night_ap(self, count=1):
        """推进夜晚时间"""
        self.night_ap -= count

    def refresh_shop(self):
        """刷新普通礼品店货架（从 gift_pool 抽取 <= current_tier 的 10 个）"""
        import random
        from item_data import ITEM_DB
        
        eligible_items = []
        for key, data in ITEM_DB.items():
            if data.get("type") != "shop":
                continue
            # 排除 legacy alias 条目，避免重复/误判
            if data.get("is_legacy_alias"):
                continue
            # 礼品店只从 gift_pool 抽取
            if data.get("shop_group") != "gift":
                continue
            if data.get("tier", 1) > self.current_tier:
                continue
            # Unique：购买过就从可抽取库移除（避免反复购买）
            if data.get("is_unique") and key in getattr(self, "bought_unique_items", set()):
                continue
                
            eligible_items.append(key)
            
        sampled = random.sample(eligible_items, min(10, len(eligible_items)))
        self.shop_shelf = sampled + [None] * (10 - len(sampled))

    def refresh_mystery_shop(self):
        """神秘商店不走刷新抽样机制：货架由会话判定成功后逐步上架。"""
        return

    def reset_mystery_chat_daily_if_needed(self):
        """当跨天后，重置神秘商店每日会话次数和临时会话状态。"""
        if getattr(self, "mystery_chat_last_day", 0) != self.day:
            self.mystery_chat_last_day = self.day
            self.mystery_chat_rounds_used = 0
            self.mystery_chat_active = False
            self.mystery_chat_question = ""
            self.mystery_chat_candidate_item = None
            self.mystery_chat_solved_today = False
            self.mystery_chat_exhausted_today = False
            self.mystery_chat_history = []

    def get_max_hunger(self):
        """实时计算受【健康】影响的饥饿值上限"""
        eff_stats = self.get_effective_stats()
        return 100 + (eff_stats.get('health', 10) - 10) * 5

    def new_day(self):
        """结算跨天的数据：恢复保底心力、处理治愈值倒计时、伤口死亡判定等"""
        import time
        time.sleep(1)
        
        # 1. 恢复保底心力 (女主死亡后不再恢复)
        if not getattr(self, 'is_miaomiao_dead', False):
            self.energy = min(200, self.energy + 10)
        
        # 2. 治愈值指数衰减
        if getattr(self, 'visited_today', False):
            self.consecutive_missed_days = 0
        else:
            self.consecutive_missed_days += 1
            # 只有还没死且还在1、2层时才扣除治愈度
            if self.current_tier < 3 and not getattr(self, 'is_miaomiao_dead', False):
                decay = 2 ** self.consecutive_missed_days
                self.healing_tiers[self.current_tier] -= decay
                
                # 如果治愈度归零，触发女主死亡
                if self.healing_tiers[self.current_tier] <= 0:
                    self.is_miaomiao_dead = True
                    self.healing_tiers[self.current_tier] = 0

        # 2.5 女主每日饱食度扣减（私影阶段）
        self.miaomiao_hunger_daily_info = {}
        if getattr(self, 'location', 'cinema') == 'cinema' and self.current_tier == 1 and not getattr(self, 'is_miaomiao_dead', False):
            hunger_before = max(0, int(getattr(self, 'miaomiao_hunger', 50)))
            hunger_cost = min(45, hunger_before)
            self.miaomiao_hunger = max(0, hunger_before - 45)
            healing_penalty = 0
            if hunger_cost == 0:
                healing_penalty = 4
            elif 0 < hunger_cost < 30:
                healing_penalty = 1
            elif hunger_cost > 45:
                healing_penalty = 0
            if healing_penalty > 0:
                self.healing_tiers[self.current_tier] = max(0, self.healing_tiers[self.current_tier] - healing_penalty)
                if self.healing_tiers[self.current_tier] <= 0:
                    self.is_miaomiao_dead = True
                    self.has_seen_death_event = False
            self.miaomiao_hunger_daily_info = {
                "before": hunger_before,
                "cost": hunger_cost,
                "after": self.miaomiao_hunger,
                "healing_penalty": healing_penalty
            }

        # 3. 终极崩溃判定 (改为了伤口数量 >= 10)
        if len(self.wounds) >= 10:
            return False

        # 4. 时间与行动点重置
        self.day += 1
        self.turn = 0
        self.days_in_tier += 1
        # 末日倒计时衰减
        if getattr(self, 'doomsday_active', False) and getattr(self, 'doomsday_days_left', 0) > 0:
            self.doomsday_days_left -= 1
        self.night_ap = getattr(self, 'max_night_ap', 10)
        self.visited_today = False

        expired_buffs = []
        for stat_key, buff_data in list(self.buffs.items()):
            buff_data['duration'] -= 1
            if buff_data['duration'] <= 0:
                expired_buffs.append(stat_key)
        for k in expired_buffs:
            del self.buffs[k]

        if hasattr(self, 'addictions'):
            # 使用 list() 包装 keys，因为我们要在循环中可能删除字典的键
            for med_id in list(self.addictions.keys()):
                self.addictions[med_id] = max(0, self.addictions[med_id] - 2)
                # 为了保持数据库干净，如果成瘾值降到 0，直接把它从记录里抹除
                if self.addictions[med_id] == 0:
                    del self.addictions[med_id]
        
        for topic, mems in getattr(self, 'today_buffer', {}).items():
            if topic not in self.active_memories:
                self.active_memories[topic] = []
            self.active_memories[topic].extend(mems)
            
        self.today_buffer = {}
        self.today_chat_history = []
        self.unseen_memories = []

        self.refresh_shop()
        self.update_checkpoint()
        self.save_to_db()
        return True

    def add_item(self, item_name):
        self.inventory.append(item_name)

    def check_energy_collapse(self):
        """检定心力是否枯竭，如果枯竭则触发本能寻找妹妹"""
        if self.energy <= 0:
            self.energy = 0  # 心力最低为 0
            self.turn = self.max_turns_per_day + 1 # 强制切断白天，进入黑夜
            return True
        return False

    def print_hud(self, is_night=False):
        """双形态 HUD 面板"""
        print("\n" + "═"*50)
        if not is_night:
            time_blocks = "■" * (self.turn - 1) + "□" * (self.max_turns_per_day - self.turn + 1)
            if self.turn > self.max_turns_per_day: time_blocks = "■" * self.max_turns_per_day
            print(f" ☀️ Day {self.day} | 进度: [{time_blocks}] {min(self.turn, 12)}/12")
            print(f" 🩸 心力: {self.energy:03d}/100 | 💰 资产: ¥{self.money}")
        else:
            ap_blocks = "♥" * self.night_ap + "♡" * (self.max_night_ap - self.night_ap)
            print(f" 🌙 Day {self.day} | 陪伴精力: [{ap_blocks}]")
            print(f" 🩸 心力: {self.energy:03d}/100 | 🩹 治愈度 (Tier {self.current_tier}): {self.healing_tiers[self.current_tier]}/100")
            
        print("═"*50)

    def has_save(self):
        """检查数据库中是否有真实的游戏进度"""
        data = supa.table("users").select("game_state").eq("id", self.user_id).execute()
        if data.data:
            game = data.data[0].get("game_state")
            # 如果 game_state 不是空的字典，且里面有 day 属性，说明有存档
            if game and "day" in game:
                return True
        return False

    def clear_save(self):
        """清空数据库中的存档，准备新游戏"""
        supa.table("users").update({"game_state": {}}).eq("id", self.user_id).execute()
        print(">> 旧存档已销毁。")
