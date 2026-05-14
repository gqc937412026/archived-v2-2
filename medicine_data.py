# medicine_data.py

MEDICINE_DB = {
    "med_health_1": {
        "name": "氨甲环酸-生肌复合物",
        "desc": "暗红色的粗制外伤药。能通过抑制纤维蛋白溶解来快速止血，并刺激肉芽组织生长强行收拢创口，但无法完全消除深层的组织发炎。",
        "stat": "health",
        "heal_amount": 20,
        "price": 200,
        "type": "medicine"
    },
    "med_intuition_1": {
        "name": "胞磷胆碱钠修复滴剂",
        "desc": "微绿色的生物制剂。能通过降低脑血管阻力来修复轻度受损的神经回路，部分清除感知滤网上的“信息污染”，短暂压制杂音。",
        "stat": "intuition",
        "heal_amount": 20,
        "price": 200,
        "type": "medicine"
    },
    "med_eq_1": {
        "name": "盐酸丁螺环酮喷雾",
        "desc": "一种非苯二氮䓬类抗焦虑药物。能快速抑制过载的杏仁核活动，强行切断你在社交受挫后产生的植物神经紊乱与心理应激反应。",
        "stat": "eq",
        "heal_amount": 20,
        "price": 200,
        "type": "medicine"
    },
    "med_iq_1": {
        "name": "吡拉西坦衍生物",
        "desc": "冰冷的蓝色促智液。能直接作用于大脑皮层，激活腺苷酸激酶，在短时间内冲刷掉堆积的神经代谢废物，驱散笼罩理智的脑雾。",
        "stat": "iq",
        "heal_amount": 20,
        "price": 220,
        "type": "medicine"
    },
    "buff_health_1": {
        "name": "金牛能量饮料",
        "desc": "常见功能饮料，含咖啡因、牛磺酸和糖分。短时间内可提升清醒度与体感活力，缓解疲劳感。",
        "stat": "health",
        "heal_amount": 0, 
        "buff_value": 2,
        "addiction_rate": 10,
        "price": 40,
        "type": "buff_medicine"
    },
    "buff_intuition_1": {
        "name": "云岚薄荷爆珠香烟",
        "desc": "薄荷型卷烟，入口刺激感明显。尼古丁可在短时内提高警觉水平与环境注意力。",
        "stat": "intuition",
        "heal_amount": 0,
        "buff_value": 2,
        "addiction_rate": 10,
        "price": 40,
        "type": "buff_medicine"
    },
    "buff_eq_1": {
        "name": "谷维宁片",
        "desc": "常见镇静助眠类片剂，用于缓解紧张、烦躁和应激反应。可在短时间内降低情绪波动。",
        "stat": "eq",
        "heal_amount": 0,
        "buff_value": 2,
        "addiction_rate": 10,
        "price": 40,
        "type": "buff_medicine"
    },
    "buff_iq_1": {
        "name": "清醒因咖啡因片",
        "desc": "标准剂量咖啡因制剂，常用于抗困与提高专注。可在短时内提升信息处理速度与思维清晰度。",
        "stat": "iq",
        "heal_amount": 0,
        "buff_value": 2,
        "addiction_rate": 10,
        "price": 40,
        "type": "buff_medicine"
    },
    "buff_energy_1": {
        "name": "布洛芬缓释胶囊",
        "desc": "常见止痛退热药。可短时缓解肌肉与关节疼痛，降低劳作过程中的痛感反馈。",
        "stat": "energy_cost", 
        "heal_amount": 0,
        "buff_value": 1,
        "addiction_rate": 15,
        "price": 75,
        "type": "buff_medicine"
    },
    "buff_hidden_health_1": {
        "name": "苯丙酸诺龙注射液",
        "desc": "强效合成代谢类固醇。绕过人体的保护机制，强行透支骨髓潜能爆发出惊人的体能。",
        "stat": "health",
        "heal_amount": 0,
        "buff_value": 9,
        "addiction_rate": 20,
        "price": 80,
        "type": "buff_medicine",
        "hidden_tier": 2
    },
    "buff_hidden_intuition_1": {
        "name": "二甲基色胺 (DMT)",
        "desc": "高纯度致幻剂精馏物。它能打破大脑的感官过滤屏障，让你捕捉到空气中最隐秘的危险信号。",
        "stat": "intuition",
        "heal_amount": 0,
        "buff_value": 9,
        "addiction_rate": 20,
        "price": 80,
        "type": "buff_medicine",
        "hidden_tier": 2
    },
    "buff_hidden_eq_1": {
        "name": "亚甲二氧基甲基苯丙胺",
        "desc": "非法的精神共鸣药剂（MDMA）。疯狂榨取血清素，让你在面对任何人时都展现出病态的狂热同理心。",
        "stat": "eq",
        "heal_amount": 0,
        "buff_value": 9,
        "addiction_rate": 20,
        "price": 80,
        "type": "buff_medicine",
        "hidden_tier": 2
    },
    "buff_hidden_iq_1": {
        "name": "莫达非尼原液",
        "desc": "军用级中枢觉醒剂。切断疲劳信号传递，让大脑皮层在48小时内保持绝对冰冷、高速的逻辑推演。",
        "stat": "iq",
        "heal_amount": 0,
        "buff_value": 9,
        "addiction_rate": 20,
        "price": 80,
        "type": "buff_medicine",
        "hidden_tier": 2
    },
    "buff_hidden_energy_1": {
        "name": "盐酸羟考酮",
        "desc": "半合成的阿片类强效镇痛药。彻底麻痹痛觉神经，让你像一具不知疲倦的机器一样无视劳作的透支。",
        "stat": "energy_cost",
        "heal_amount": 0,
        "buff_value": 3,
        "addiction_rate": 30,
        "price": 150,
        "type": "buff_medicine",
        "hidden_tier": 2
    }
}
