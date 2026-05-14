import csv
import json
import os

def _parse_bool(v: str) -> bool:
    v = (v or "").strip().upper()
    return v == "TRUE" or v == "T" or v == "1"

def build_item_data(csv_path="items.csv", output_path="item_data.py"):
    """
    构建统一的 ITEM_DB。
    - 如果检测到 `gift_items.csv` / `mystery_items.csv`，会合并两份文件生成；
    - 向后兼容：如果行里提供 legacy_key，会把旧 key 做成别名条目，并导出 LEGACY_TO_CANONICAL。
    """
    base_dir = os.path.dirname(os.path.abspath(__file__))

    # 优先使用拆分后的 CSV（如果存在）
    gift_csv = os.path.join(base_dir, "gift_items.csv")
    mystery_csv = os.path.join(base_dir, "mystery_items.csv")
    csv_paths = []

    if os.path.exists(gift_csv) and os.path.exists(mystery_csv):
        csv_paths = [gift_csv, mystery_csv]
    else:
        csv_paths = [os.path.join(base_dir, csv_path)]

    output_path = os.path.join(base_dir, output_path)

    for p in csv_paths:
        if not os.path.exists(p):
            print(f"[错误] 找不到 {p}。")
            return

    item_db = {}
    legacy_to_canonical = {}

    try:
        for csv_p in csv_paths:
            # 使用 utf-8-sig 防止 Excel 的 BOM 幽灵字符报错
            with open(csv_p, mode='r', encoding='utf-8-sig') as f:
                reader = csv.DictReader(f)

                for row in reader:
                    item_key = (row.get('item_key', '') or '').strip()
                    if not item_key:
                        continue

                    legacy_key = (row.get('legacy_key', '') or '').strip()

                    # 如果你的表头没有 type，就默认当作 shop
                    item_type = (row.get('type', '') or '').strip() or "shop"

                    # 处理目标情结 (如果是空则转换为 None)
                    t_complex = (row.get('target_complex', '') or '').strip()
                    if not t_complex:
                        t_complex = None

                    # 基础属性
                    energy_bonus_raw = (row.get('energy_bonus', '') or '').strip()
                    healing_value_raw = (row.get('healing_value', '') or '').strip()
                    item_data = {
                        "type": item_type,
                        "name": (row.get('name', '') or '').strip(),
                        "desc": (row.get('desc', '') or '').strip(),
                        "target_complex": t_complex,
                        "energy_bonus": int(energy_bonus_raw) if energy_bonus_raw else 0,
                        "healing_value": int(healing_value_raw) if healing_value_raw else 0,
                        # 用于分流礼品店/神秘店
                        "shop_group": (row.get('shop_group', '') or '').strip() or "gift",
                    }
                
                    # 如果是商店物品，追加价格和隐藏属性
                    if item_data["type"] == "shop":
                        price_raw = (row.get('price', '') or '').strip()
                        tier_raw = (row.get('tier', '') or '').strip()
                        item_data["price"] = int(price_raw) if price_raw else 0
                        item_data["is_hidden"] = _parse_bool(row.get('is_hidden', 'FALSE'))
                        unlock_word = (row.get('unlock_word', '') or '').strip()
                        item_data["unlock_word"] = unlock_word if unlock_word else None
                        item_data["tier"] = int(tier_raw) if tier_raw else 1
                        item_data["is_unique"] = _parse_bool(row.get('is_unique', 'FALSE'))

                    # canonical
                    item_data["canonical_key"] = item_key
                    item_data["is_legacy_alias"] = False
                    item_db[item_key] = item_data

                    # legacy alias
                    if legacy_key and legacy_key != item_key:
                        alias_data = dict(item_data)
                        alias_data["is_legacy_alias"] = True
                        alias_data["canonical_key"] = item_key
                        item_db[legacy_key] = alias_data
                        legacy_to_canonical[legacy_key] = item_key

    except Exception as e:
        print(f"[严重错误] 读取 CSV 时发生异常: {e}")
        return

    # ==========================================
    # 生成 Python 代码
    # ==========================================
    try:
        with open(output_path, "w", encoding="utf-8") as f:
            f.write("# ==========================================\n")
            f.write("# 此文件由 build_item_data.py 自动生成，请勿手动修改！\n")
            f.write("# ==========================================\n\n")
            
            # 格式化字典，使 Python 能够识别 null -> None
            dict_str = json.dumps(item_db, ensure_ascii=False, indent=4)
            dict_str = dict_str.replace("null", "None").replace("true", "True").replace("false", "False")
            
            f.write(f"ITEM_DB = {dict_str}\n\n")
            legacy_map_str = json.dumps(legacy_to_canonical, ensure_ascii=False, indent=4)
            legacy_map_str = legacy_map_str.replace("null", "None").replace("true", "True").replace("false", "False")
            f.write(f"LEGACY_TO_CANONICAL = {legacy_map_str}\n\n")
            
            # 追加辅助检索函数
            helper_functions = """
# ==========================================
# 辅助与检索函数 (供其他模块调用)
# ==========================================

def get_item_data(item_key):
    \"\"\"通过键名获取物品的完整数据，如果不存在则返回 None\"\"\"
    return ITEM_DB.get(item_key, None)

def get_visible_shop_items():
    \"\"\"获取商店里所有【未隐藏】的普通商品列表\"\"\"
    visible_items = {}
    for key, data in ITEM_DB.items():
        if data.get("type") == "shop" and not data.get("is_hidden"):
            visible_items[key] = data
    return visible_items

def try_unlock_hidden_items(password):
    \"\"\"
    检查玩家输入的暗语。
    如果暗语正确，将对应的隐藏商品 is_hidden 属性改为 False（永久解锁），
    并返回解锁了多少件新商品。
    \"\"\"
    unlocked_count = 0
    for key, data in ITEM_DB.items():
        if data.get("type") == "shop" and not data.get("is_legacy_alias", False) and data.get("is_hidden"):
            if data.get("unlock_word") == password:
                data["is_hidden"] = False
                unlocked_count += 1
    return unlocked_count
"""
            f.write(helper_functions)
            
        print(f"✨ 成功生成 {output_path}！共收录 {len(item_db)} 件物品/线索。")
        
    except Exception as e:
        print(f"[严重错误] 生成 Python 文件时失败: {e}")

if __name__ == "__main__":
    print("开始构建物品数据库...")
    build_item_data()