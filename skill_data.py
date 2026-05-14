# skill_data.py

# ==========================================
# 梦魇战斗技能表 (绑定四维属性解锁)
# ==========================================
SKILLS = {
    "attack": {
        "name": "普通攻击", 
        "req_stat": "none", 
        "req_val": 0, 
        "ap_cost": 1, 
        "type": "damage",
        "value": 5, # 基础伤害
        "desc": "最原始的攻击，消耗 1 AP，造成基础伤害。"
    },
    "skill_s": {
        "name": "暴怒狂击", 
        "req_stat": "health", 
        "req_val": 15, 
        "ap_cost": 2, 
        "type": "damage",
        "value": 10, 
        "desc": "【需 体魄 S ≥ 15】消耗 2 AP，倾泻你的愤怒，造成巨大伤害。"
    },
    "skill_n": {
        "name": "弱点洞悉", 
        "req_stat": "intuition", 
        "req_val": 15, 
        "ap_cost": 1, 
        "type": "dodge",
        "value": 1, 
        "desc": "【需 直觉 N ≥ 15】消耗 1 AP，本回合敌人的攻击将绝对落空。"
    },
    "skill_f": {
        "name": "情感剥离", 
        "req_stat": "eq", 
        "req_val": 15, 
        "ap_cost": 2, 
        "type": "heal",
        "value": 15, 
        "desc": "【需 情商 F ≥ 15】消耗 2 AP，强行缝合精神创伤，恢复自身 40 点心力(HP)。"
    },
    "skill_t": {
        "name": "绝对算计", 
        "req_stat": "iq", 
        "req_val": 12, 
        "ap_cost": 3, 
        "type": "damage_and_stun",
        "value": 20, 
        "desc": "【需 智商 T ≥ 12】消耗 3 AP，找出逻辑漏洞造成伤害，并让怪物下回合无法行动。"
    }
}