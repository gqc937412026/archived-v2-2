# wound_data.py

# ==========================================
# RPG 伤口与负面状态配置表
# ==========================================
# stat: 对应削弱的四维属性 (health, eq, intuition, iq)
# penalty: 削弱该属性的点数
# max_healing: 彻底治愈该伤口需要的“包扎值”

WOUND_DB = {
    "w_health_starve": {
        "name": "急性代谢代偿", 
        "desc": "严重热量摄入不足引发的机体自噬反应。胃酸过度分泌侵蚀胃壁黏膜，伴随低血糖症导致的阵发性眩晕与肌肉无力，患者躯体核心发力显著受限。", 
        "stat": "health", 
        "penalty": 2, 
        "max_healing": 30
    },
    "w_health_1": {
        "name": "浅表裂伤伴感染", 
        "desc": "锐器割裂真皮层后未及时消毒引发的局部非特异性炎症。患处伴有组织液渗出与红肿热痛，持续的炎性介质释放轻度限制了周边肌肉的收缩效率。", 
        "stat": "health", 
        "penalty": 2, 
        "max_healing": 30
    },
    "w_health_2": {
        "name": "呼吸道黏膜化学性损伤", 
        "desc": "吸入刺激性微小颗粒或挥发性气体导致的呼吸道黏膜无菌性炎症。肺底毛细血管呈现应激性收缩，深呼吸时易诱发痉挛性干咳，轻度影响血氧交换效率。", 
        "stat": "health", 
        "penalty": 2, 
        "max_healing": 30
    },
    "w_health_strain": {
        "name": "深层肌筋膜劳损", 
        "desc": "长期超负荷机械运动引发的深层肌纤维与筋膜微观撕裂。局部乳酸堆积且循环代谢受阻，肌肉主动收缩时伴随阵发性刺痛与轻微痉挛，肢体爆发力下降。", 
        "stat": "health", 
        "penalty": 3, 
        "max_healing": 40
    },
    "w_health_contusion": {
        "name": "闭合性软组织挫伤", 
        "desc": "钝性外力撞击导致的皮下毛细血管破裂与组织液渗出。患处出现明显的皮下瘀斑与无菌性水肿，关节活动度受阻，牵拉周边软组织时伴发急性钝痛。", 
        "stat": "health", 
        "penalty": 3, 
        "max_healing": 40
    },
    "w_health_crush": {
        "name": "胸腹部局限性挤压伤", 
        "desc": "躯干受短时强外力挤压造成的肋软骨隐裂与脏器轻度挫伤。胸廓扩张时引发周边组织的炎性刺激，呼吸伴有微弱血腥味与牵扯痛，躯干承重能力被生理性抑制。", 
        "stat": "health", 
        "penalty": 4, 
        "max_healing": 50
    },
    "w_health_laceration": {
        "name": "深层软组织裂伤", 
        "desc": "高动能锐器切割造成的肌层及筋膜层开放性创口。创面较深且肉芽组织生长缓慢，在进行高强度躯体活动时，易导致结痂撕裂与继发性渗血。", 
        "stat": "health", 
        "penalty": 4, 
        "max_healing": 50
    },
    "w_health_spinal": {
        "name": "急性腰椎间盘膨出", 
        "desc": "长期不良受力或高频躯体震颤引发的腰椎纤维环部分破裂与髓核轻度膨出。膨出物压迫脊神经根，导致腰背部至下肢出现放射性锐痛与麻木，躯干直立困难。", 
        "stat": "health", 
        "penalty": 3, 
        "max_healing": 45
    },
    "w_health_tinnitus": {
        "name": "继发性前庭耳蜗病变", 
        "desc": "由持续性高分贝声学刺激或空间频繁位移引发的内耳迷路水肿。表现为持续的高频神经性耳鸣与偶发性眩晕，空间平衡感与听觉分辨率中度受损。", 
        "stat": "health", 
        "penalty": 3, 
        "max_healing": 45
    },
    "w_health_lumbar_sprain": {
        "name": "急性腰部软组织扭伤", 
        "desc": "核心肌群与腰椎小关节在超负荷承重下发生的急性撕裂与错位。腰部出现剧烈的持续性牵涉痛，躯干的屈伸与旋转功能受到严重的器质性限制。", 
        "stat": "health", 
        "penalty": 3, 
        "max_healing": 45
    },
    "w_health_ulcer": {
        "name": "急性应激性胃黏膜病变", 
        "desc": "剧烈情绪波动、长期疲劳或饮食不规律诱发的胃黏膜缺血与微小溃疡。胃酸异常分泌导致上腹部出现阵发性绞痛与灼烧感，伴随食欲减退与消化道痉挛。", 
        "stat": "health", 
        "penalty": 3, 
        "max_healing": 45
    },
    "w_health_blunt": {
        "name": "深层闭合性肌挫伤", 
        "desc": "遭受高强度外力击打造成的深层肌纤维断裂与肌间血肿。局部组织张力增高，血肿压迫周边末梢神经，患肢在进行抗阻运动时伴发强烈的撕扯样钝痛。", 
        "stat": "health", 
        "penalty": 4, 
        "max_healing": 50
    },
    "w_intuition_neurotoxin": {
        "name": "神经毒性物质微量沉积", 
        "desc": "长期接触有害挥发物或重金属微粒导致的轻度中枢神经系统中毒。毒性介质微量渗入血脑屏障，表现为间歇性偏头痛、末梢神经震颤及直觉反应速率的非完全性退化。", 
        "stat": "intuition", 
        "penalty": 3, 
        "max_healing": 45
    },
    "w_intuition_migraine": {
        "name": "感觉超负荷症候群", 
        "desc": "持续处于高强度多感官刺激下诱发的中枢神经系统调节失衡。额叶皮层处于异常的应激放电状态，伴发搏动性偏头痛及对声光的病理性敏感，环境甄别与直觉判断能力受损。", 
        "stat": "intuition", 
        "penalty": 3, 
        "max_healing": 45
    },
    "w_intuition_insomnia": {
        "name": "神经衰弱伴原发性失眠", 
        "desc": "长期处于精神高压与应激警戒状态引发的交感神经持续亢进。脑内神经递质代谢紊乱破坏了正常的睡眠节律，表现为入睡困难、浅眠易醒，日间感知敏锐度显著下降。", 
        "stat": "intuition", 
        "penalty": 3, 
        "max_healing": 45
    },
    "w_intuition_paranoia": {
        "name": "反应性偏执状态", 
        "desc": "在持续的潜在威胁或高压人际博弈环境中诱发的防御性心理畸变。大脑边缘系统对风险线索的过滤阈值降低，导致个体对环境细节保持过度的警觉与无端猜疑。", 
        "stat": "intuition", 
        "penalty": 3, 
        "max_healing": 45
    },
    "w_intuition_vestibular": {
        "name": "急性前庭神经炎", 
        "desc": "由长期体位受限或有害气味刺激诱发的内耳前庭器官无菌性炎症。迷路水肿导致平衡信号传导紊乱，患者常伴发阵发性眩晕、恶心及一过性的空间定向力减退。", 
        "stat": "intuition", 
        "penalty": 3, 
        "max_healing": 45
    },
    "w_intuition_anxiety": {
        "name": "广泛性焦虑障碍", 
        "desc": "长期精神内耗与高压防御引发的杏仁核过度活跃。中枢神经对潜在危机的预期被异常放大，表现为持续的游离性焦虑、自主神经功能失调，以及静息状态下的心悸与多汗。", 
        "stat": "intuition", 
        "penalty": 3, 
        "max_healing": 45
    },
    "w_intuition_hypervigilance": {
        "name": "慢性交感神经亢进症", 
        "desc": "长期暴露于高风险反馈回路中导致的神经内分泌轴失调。下丘脑-垂体-肾上腺轴长期过度分泌皮质醇，表现为对微小环境变动的异常惊跳反应与应激性心动过速。", 
        "stat": "intuition", 
        "penalty": 3, 
        "max_healing": 45
    },
    "w_eq_depersonalization": {
        "name": "一过性人格解体障碍", 
        "desc": "在长期的道德冲突或情感剥削中诱发的防御性心理分离机制。大脑的情感处理中枢发生抑制，主观上产生脱离自身躯体或现实环境的旁观者体验，伴发暂时的情感麻木。", 
        "stat": "eq", 
        "penalty": 3, 
        "max_healing": 45
    },
    "w_eq_social_phobia": {
        "name": "继发性社交焦虑障碍", 
        "desc": "长期承受负向社交反馈或人际挫折导致的认知评估机制紊乱。在面对日常社交场景时，杏仁核异常激活，诱发心悸、震颤等显著的自主神经亢进症状，产生社交回避倾向。", 
        "stat": "eq", 
        "penalty": 3, 
        "max_healing": 45
    },
    "w_eq_facial_spasm": {
        "name": "局限性面肌痉挛", 
        "desc": "长期在心理抗拒状态下强行维持刻板的表情管理，导致面神经分支微血管受压及局部缺血。面部表情肌出现不受控制的阵发性抽动，进而干扰正常的非语言情绪表达。", 
        "stat": "eq", 
        "penalty": 3, 
        "max_healing": 45
    },
    "w_eq_auditory_hallucination": {
        "name": "心因性听觉过敏与幻听", 
        "desc": "长期处于高声学负荷或充斥语言暴力的环境中诱发的躯体化症状。听觉中枢的信号过滤机制受损，在安静状态下偶发耳鸣或残留的片段化人声幻听，伴有易激惹的焦躁情绪。", 
        "stat": "eq", 
        "penalty": 3, 
        "max_healing": 45
    },
    "w_eq_apathy": {
        "name": "获得性情感迟钝症", 
        "desc": "大脑为防御过度的同理心消耗而产生的自我保护性神经递质抑制。边缘系统的活跃度呈现病理性降低，表现为对外界刺激缺乏正常的情绪张力，表情呆板，共情阈值显著升高。", 
        "stat": "eq", 
        "penalty": 3, 
        "max_healing": 45
    },
    "w_eq_compassion_fatigue": {
        "name": "同情疲劳综合征", 
        "desc": "持续的高强度情绪劳动与共情消耗引发的神经递质代谢失代偿。边缘系统对痛觉与求救信号的反馈阈值显著升高，表现为持续的情感冷漠、社交退缩及间歇性的胸闷与心悸。", 
        "stat": "eq", 
        "penalty": 3, 
        "max_healing": 45
    },
    "w_eq_moral_injury": {
        "name": "道德创伤症候群", 
        "desc": "个体行为与内在认知基线长期背离引发的深层神经回路异常。前额叶皮层与杏仁核的交互出现放电紊乱，表现为阵发性静息心率过速、顽固性失眠及伴发的持续性认知失调。", 
        "stat": "eq", 
        "penalty": 3, 
        "max_healing": 45
    },
    "w_eq_empathy_fatigue": {
        "name": "情感耗竭状态", 
        "desc": "长期情感压抑与超负荷情绪输出导致的大脑奖赏回路钝化。多巴胺受体发生代偿性下调，表现为对日常社交刺激的反应迟钝、慢性疲劳感及难以逆转的情感麻木。", 
        "stat": "eq", 
        "penalty": 3, 
        "max_healing": 45
    },
    "w_eq_cognitive_dissonance": {
        "name": "认知失调性焦虑", 
        "desc": "长期处于逻辑或道德冲突状态诱发的焦虑障碍。持续的心理防御机制异常激活导致自主神经功能紊乱，表现为多汗、睡眠障碍及对外界质询的过度防卫反应。", 
        "stat": "eq", 
        "penalty": 3, 
        "max_healing": 45
    },
    "w_eq_dissociation": {
        "name": "解离性身份错乱", 
        "desc": "频繁的角色切换与心理伪装引发的神经网络整合功能一过性断裂。额叶皮质对自我意识的锚定能力衰退，表现为记忆碎片化、自我客体化及间歇性的现实抽离体验。", 
        "stat": "eq", 
        "penalty": 3, 
        "max_healing": 45
    },
    "w_eq_affective_blockade": {
        "name": "情感共振阻滞", 
        "desc": "中枢神经系统对持续高压情感输入的自我保护性阻断。神经递质传输回路出现功能性迟滞，表现为对外界情绪刺激缺乏正常共鸣、社交互动反馈显著延迟。", 
        "stat": "eq", 
        "penalty": 3, 
        "max_healing": 45
    },
    "w_iq_visual_cortex": {
        "name": "视觉皮层疲劳综合征", 
        "desc": "持续接受高频闪烁或高密度视觉刺激诱发的枕叶神经异常放电。表现为视野中央出现一过性闪光盲点、眼球后方牵涉痛，并伴随短暂的空间定向力减退。", 
        "stat": "iq", 
        "penalty": 3, 
        "max_healing": 45
    },
    "w_iq_vicarious_trauma": {
        "name": "替代性创伤症", 
        "desc": "大量摄入极端负面信息导致边缘系统与多巴胺奖赏回路的病理性抑制。表现为对常规刺激的神经反馈迟钝，深层共情机制受损，以及慢性的睡眠结构破坏。", 
        "stat": "iq", 
        "penalty": 3, 
        "max_healing": 45
    },
    "w_iq_retinal_vasospasm": {
        "name": "视网膜血管痉挛", 
        "desc": "视网膜中央动脉及其分支发生的病理性短暂收缩，导致眼底局部组织急性缺血缺氧。表现为阵发性视野缺损、视力模糊，伴随眼部牵拉痛与轻度畏光。", 
        "stat": "iq", 
        "penalty": 3, 
        "max_healing": 45
    },
    "w_iq_autonomic_dysfunction": {
        "name": "交感神经系统紊乱", 
        "desc": "长期超负荷脑力作业与睡眠剥夺引发的植物神经功能失代偿。表现为静息心率过速、血管搏动性偏头痛，以及大脑皮层对复杂逻辑处理的保护性迟缓。", 
        "stat": "iq", 
        "penalty": 3, 
        "max_healing": 45
    },
    "w_iq_cervical_spondylosis": {
        "name": "神经根型颈椎劳损", 
        "desc": "长期固定姿势导致的颈椎生理曲度改变及椎间盘轻度突出。突起物压迫颈丛神经根，表现为上肢放射性麻木、刺痛，以及椎动脉供血不足引发的阵发性眩晕。", 
        "stat": "iq", 
        "penalty": 3, 
        "max_healing": 45
    },
    "w_iq_neurasthenia": {
        "name": "神经衰弱综合征", 
        "desc": "持续高负荷认知作业与生物钟紊乱引发的神经突触传递效率下降。表现为顽固性入睡困难、短时记忆减退，以及高强度用脑后易诱发的器质性偏头痛。", 
        "stat": "iq", 
        "penalty": 3, 
        "max_healing": 45
    },
    "w_iq_sensory_deprivation": {
        "name": "感觉剥夺性解离", 
        "desc": "长期处于单一感官聚焦及环境刺激匮乏状态下，顶叶空间感知中枢出现的器质性抑制。表现为对物理触觉的病理性迟钝、躯体漂浮感及轻微的定向障碍。", 
        "stat": "iq", 
        "penalty": 3, 
        "max_healing": 45
    },
    "w_iq_cranial_neuralgia": {
        "name": "继发性三叉神经痛", 
        "desc": "长期的颈部肌肉紧张与视觉疲劳诱发的颅神经病变。三叉神经分支出现异常放电，表现为面颊、眼眶及颞部突发的短暂电击样或针刺样锐痛。", 
        "stat": "iq", 
        "penalty": 3, 
        "max_healing": 45
    },
    "w_iq_tension_headache": {
        "name": "紧张型头痛", 
        "desc": "持续的高压认知负荷与静力性姿势导致颅周及颈项部肌肉等长收缩引发的局部缺血。表现为双侧枕额部紧束样钝痛，伴随注意力涣散与轻度自主神经反馈失调。", 
        "stat": "iq", 
        "penalty": 3, 
        "max_healing": 45
    },
    "w_intuition_cognitive_dissociation": {
        "name": "反应性认知解离", 
        "desc": "高频处理海量碎片化信息导致的前额叶皮层抑制能力过载。表现为对有效信息的筛选机制受损，伴随间歇性的现实抽离感与情感反馈迟滞。", 
        "stat": "intuition", 
        "penalty": 3, 
        "max_healing": 45
    },
    "w_iq_cerebral_vasospasm": {
        "name": "脑血管痉挛性偏头痛", 
        "desc": "长期精神高度紧张状态下，脑膜中动脉发生的病理性收缩与舒张异常。表现为搏动性剧烈头痛，伴随单侧视野受限、轻度恶心及对声光刺激的生理性抗拒。", 
        "stat": "iq", 
        "penalty": 3, 
        "max_healing": 45
    },
    "w_intuition_depersonalization": {
        "name": "继发性人格解体", 
        "desc": "长期处于极端心理冲突与情绪高压中诱发的防御性分离机制。边缘系统神经反馈受限，表现为对自我躯体和行为产生旁观者错觉，并伴随持续的情感钝化。", 
        "stat": "intuition", 
        "penalty": 3, 
        "max_healing": 45
    },


    "w_health_blunt_trauma": {
        "name": "闭合性钝器创伤", 
        "desc": "躯干遭受高动能物理冲击引发的肌纤维断裂与深层血肿。患处呈现广泛性皮下瘀斑，组织张力显著增高，静息状态下亦伴随撕扯样钝痛，严重限制肢体发力。", 
        "stat": "health", 
        "penalty": 3, 
        "max_healing": 45
    },
    "w_health_achilles_tendinitis": {
        "name": "急性跟腱炎伴积液", 
        "desc": "下肢长期超负荷承重与频繁剧烈往返引发的跟腱无菌性炎症。表现为足跟后侧剧烈的撕裂样锐痛，伴发局部滑囊积液与肿胀，严重限制踝关节的背伸与跖屈功能。", 
        "stat": "health", 
        "penalty": 3, 
        "max_healing": 45
    },

    









    


    "w_withdraw_health": {
        "name": "戒断反应-诺龙",
        "desc": "停药后内源性激素分泌陷入低谷。你时常感到一阵难以名状的烦躁与低落，在与人交涉时失去了平时的耐心与伪装。",
        "stat": "eq", 
        "penalty": 2,
        "max_healing": 30
    },
    "w_withdraw_intuition": {
        "name": "戒断反应-DMT",
        "desc": "受体过度激活后的轻度解离。视神经边缘偶尔会闪过微弱的噪点，这种“脑雾”感让你的逻辑思考变得有些迟钝。",
        "stat": "iq",
        "penalty": 2,
        "max_healing": 30
    },
    "w_withdraw_eq": {
        "name": "戒断反应-MDMA",
        "desc": "血清素耗竭带来的情感宿醉。世界在你眼中仿佛蒙上了一层灰色的滤镜，神经的麻木让你对周遭环境的变动不再敏感。",
        "stat": "intuition",
        "penalty": 2,
        "max_healing": 30
    },
    "w_withdraw_iq": {
        "name": "戒断反应-莫达非尼",
        "desc": "强行阻断睡眠节律带来的反噬。肌肉纤维里堆积着挥之不去的酸痛感，身体仿佛时刻背负着无形的负重。",
        "stat": "health",
        "penalty": 2,
        "max_healing": 30
    },
    "w_withdraw_energy": {
        "name": "戒断反应-羟考酮",
        "desc": "中枢镇痛消退后的代谢补偿。被药物强行压抑的肠胃开始报复性蠕动，难以填满的空腹感加剧了你劳作时的消耗。",
        "stat": "health", # 兜底，实际效果在代码中增加打工饥饿消耗
        "penalty": 0, 
        "max_healing": 50
    },
    "w_withdraw_health_energy_drink": {
        "name": "戒断反应-能量饮料",
        "desc": "持续高咖啡因摄入后骤停引发的反跳性疲劳。你出现乏力、注意力波动和轻度头痛，身体恢复效率下降。",
        "stat": "health",
        "penalty": 4,
        "max_healing": 30
    },
    "w_withdraw_intuition_nicotine": {
        "name": "戒断反应-尼古丁",
        "desc": "尼古丁中断后的神经适应失衡。你会间歇性烦躁和分神，环境线索捕捉能力明显下滑。",
        "stat": "intuition",
        "penalty": 4,
        "max_healing": 30
    },
    "w_withdraw_eq_anxiolytic": {
        "name": "戒断反应-镇静片",
        "desc": "停用镇静药后出现情绪反跳。焦虑和易激惹提高，社交互动中的情绪稳定性下降。",
        "stat": "eq",
        "penalty": 4,
        "max_healing": 30
    },
    "w_withdraw_iq_caffeine": {
        "name": "戒断反应-咖啡因片",
        "desc": "高频提神后骤停导致脑血流调节波动。你出现头胀和思维迟缓，逻辑处理速度短时下降。",
        "stat": "iq",
        "penalty": 4,
        "max_healing": 30
    },
    "w_withdraw_energy_ibuprofen": {
        "name": "戒断反应-止痛胶囊",
        "desc": "止痛掩盖效应消退后，原有肌肉与关节不适被重新放大。劳作中的痛感和饥饿消耗同步上升。",
        "stat": "health",
        "penalty": 0,
        "max_healing": 50
    }
}