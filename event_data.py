# event_data.py

WORK_EVENTS = {
    "health_1": [
    {
        "id": "ev_h1_k1",
        "title": "废料堆里的铜线",
        "desc": "停工楼盘的废料区，老张正将一段废铜线塞进裤兜。工地规定抓获偷窃者将扣除全月工资并施以体罚。他前天提及女儿因重病急需治疗费用。",
        "options": [
            {
                "text": "制造噪音，将巡逻保安的视线引向自己",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -10, "hunger": 0, "money": 0, "msg": "成功转移了保安的注意力。你通过增加体力消耗掩盖了意图，老张带着铜线离开了现场。"},
                    {"give_wound": None, "karma": 8, "energy": -35, "hunger": 0, "money": 0, "msg": "保安未发现老张，但认定你存在违纪嫌疑。你被罚搬运两吨水泥，体力严重透支，老张安全脱身。"}
                ]
            },
            {
                "text": "保持原有的工作姿态，不做出任何反应",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "老张在未被察觉的情况下离开。临走前，他向你的方向看了一眼。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 30, "msg": "保安察觉到异常并向你盘问。为避免被牵连，你指出老张离开的方向。你获得了30元奖励金，老张被抓获。"}
                ]
            },
            {
                "text": "大声呼喊，向包工头揭发偷窃行为",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 150, "msg": "老张被当场拦截并驱逐。包工头对你的行为表示认可，并现场发放了150元现金奖励。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 50, "msg": "包工头收回铜线，随手递给你50元。周围其他工友开始刻意与你保持物理距离。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "察觉保安队长试图截留赃物的意图，以此为筹码要求释放老张并索要封口费",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 50, "msg": "保安队长为避免事端扩大，释放了老张并向你支付了50元现金。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 100, "msg": "保安队长否认截留意图，但为平息事态给了你100元并要求你离开。老张趁乱逃脱。"}
            ]
        }
    },
    {
        "id": "ev_h1_k2",
        "title": "泥水里的厚钱包",
        "desc": "搬运红砖时，你发现泥水坑中有一个属于包工头的真皮钱包，内有大量百元面额现金，金额等同于你数月的工资总和。",
        "options": [
            {
                "text": "留在原地等待失主返回",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -10, "hunger": 0, "money": 0, "msg": "在冷雨中等待一段时间后，包工头返回取走钱包，拍了拍你的肩膀。"},
                    {"give_wound": None, "karma": 8, "energy": -35, "hunger": 0, "money": 0, "msg": "在雨中长时间等待导致体温下降。包工头取走钱包，未作任何表示。你消耗了大量心力。"}
                ]
            },
            {
                "text": "将钱包交予负责看门的门卫代为归还",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "门卫如实归还了钱包，你的行为在工地内传开。你感到一定程度的心理慰藉。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 30, "msg": "门卫抽走了部分现金，并分给你30元作为封口费。你接受了这笔钱。"}
                ]
            },
            {
                "text": "确认周围无监控与目击者后，取走全部现金",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 150, "msg": "你将钱包丢弃在废墟中，藏匿了150元现金。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 50, "msg": "钱包内大部分为欠条和废纸，现金仅有几张零钞。你沾了一手泥污。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "识别出这是包工头针对工人的服从性测试，当面揭穿并要求赔偿精神损失",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 50, "msg": "包工头为掩饰尴尬，向你支付了一笔误工补偿费。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 100, "msg": "包工头面露愠色，直接塞钱要求你保持沉默。你拿着钱离开了现场。"}
            ]
        }
    },
    {
        "id": "ev_h1_p1",
        "title": "罢工的劣质搅拌机",
        "desc": "混凝土搅拌机突然卡死并冒出黑烟。包工头不在现场，若机器停转，当日计件工资将减半。",
        "options": [
            {
                "text": "徒手清理卡在齿轮组中的凝固水泥块",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -10, "hunger": 0, "money": 0, "msg": "双手沾满泥浆与机油，机器恢复运转。你对该型号搅拌机的机械传动结构有了直观了解。"},
                    {"give_wound": None, "prof": 20, "energy": -25, "hunger": 0, "money": 0, "msg": "清理过程中损坏了部分次要零件。机器恢复运转，但你被要求无偿延长两小时工作时间，肌肉记忆随之加深。"}
                ]
            },
            {
                "text": "使用铁锤敲击电机外壳以震落卡滞物",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "敲击点准确，电机恢复转动。工作效率得到提升。"},
                    {"give_wound": None, "prof": -10, "energy": 0, "hunger": -25, "money": 0, "msg": "敲击导致外壳凹陷，机器彻底锁死。你为躲避追责退至角落进食，消耗了额外物资。"}
                ]
            },
            {
                "text": "拔除电源线制造短路假象，促使全员停工",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 100, "msg": "机器彻底停止运作。你利用停工时间完成了另一项计件工作，获取了全额底薪及额外收入。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 30, "msg": "包工头返回后判定为人为破坏，扣除全员50%底薪。你仅获得了基础工时费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "观察到老技工保留了关键维修步骤，直接指出其手法并要求传授",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 60, "msg": "老技工分享了维修技巧。机器修复后效率提升，你获得了额外奖金与技术熟练度。"},
                {"give_wound": None, "prof": 0, "energy": 20, "hunger": 0, "money": 0, "msg": "老技工拒绝承认并要求你离开作业区。你在休息棚内恢复了部分体力，但未能掌握该技术。"}
            ]
        }
    },
    {
        "id": "ev_h1_p2",
        "title": "错乱的建材堆",
        "desc": "夜间卸货导致不同规格的钢筋与承重砖块混杂。按照规定，必须在天亮前完成分类码放，否则将面临全天工资的扣除。",
        "options": [
            {
                "text": "在低照度环境下，逐件进行手工测量与搬运",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": -15, "money": 0, "msg": "繁重的机械重复使你准确掌握了各建材的物理规格。饥饿感上升，但分类工作完成。"},
                    {"give_wound": None, "prof": 20, "energy": -25, "hunger": 0, "money": 0, "msg": "分类耗费了大量体力。监工对进度表示不满，你感到极度疲惫，但形成了对材料重量的肌肉记忆。"}
                ]
            },
            {
                "text": "依靠空间感与触觉进行快速分拣",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "你的分拣动作准确无误，材料处理效率达到最优标准，熟练度显著提升。"},
                    {"give_wound": None, "prof": -10, "energy": 10, "hunger": 0, "money": 0, "msg": "环境照度不足导致错误率较高。你被勒令停止作业并在旁待命，借此机会恢复了部分心力。"}
                ]
            },
            {
                "text": "仅将表层建材按规格摆放齐整，底层维持混杂状态",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 100, "msg": "监工未能发现底层异常。你利用节省出的时间变卖了部分边缘废料，获取了现金。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 30, "msg": "监工抽查发现了底层状况。你被当场扣除大部分工钱，仅获得少量遣散费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "识别出监工无法看懂分类图纸，向其提出一套虚构但高效的分类方案",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 60, "msg": "监工采纳了方案并支付了指导费。你在指挥过程中加深了对建材统筹的理解。"},
                {"give_wound": None, "prof": 0, "energy": 20, "hunger": 0, "money": 0, "msg": "监工拒绝了你的提议并让你退出作业区。你获得了一段无干扰的休息时间。"}
            ]
        }
    },
    {
        "id": "ev_h1_i1",
        "title": "污泥里的八音盒",
        "desc": "在挖掘烂尾楼地基的污泥堆时，你发现了一个带有金属光泽的方形物体。清理表层污泥后，辨认出是一个发条机械八音盒。",
        "options": [
            {
                "text": "忍受污泥的气味，徒手将其完整挖出",
                "outcomes": [
                    {"give_item": "item_music_box", "energy": -5, "hunger": 0, "money": 0, "msg": "你挖出了八音盒。发条机制尚能运转，发出规律的金属音阶。"},
                    {"give_item": "item_music_box", "energy": -15, "hunger": 0, "money": -10, "msg": "挖掘动作延误了工程进度，工头对你进行了罚款处理。你保留了挖出的八音盒。"}
                ]
            },
            {
                "text": "使用铁锹将包裹该物体的泥土整体铲出",
                "outcomes": [
                    {"give_item": "item_music_box", "energy": 0, "hunger": 0, "money": 0, "msg": "铁锹准确将八音盒从泥土中分离，物体未受损。你将其收入口袋。"},
                    {"give_item": None, "energy": 0, "hunger": 0, "money": -20, "msg": "铁锹受力出现偏差，未能掘出物体。你的作业速度被工头判定为不合格，扣除了当日餐补。"}
                ]
            },
            {
                "text": "忽略该物体，提高挖掘速度以获取进度奖金",
                "outcomes": [
                    {"give_item": None, "energy": 0, "hunger": 0, "money": 60, "msg": "你提前达到了规定的挖掘土方量，工头结算了进度奖金。"},
                    {"give_item": None, "energy": 0, "hunger": 0, "money": -25, "msg": "挖掘速度过快导致局部土层塌陷。你面临罚款及返工要求。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "察觉旁侧工友试图获取该物体的意图，先一步将其取出并要求对方支付保密费",
            "outcomes": [
                {"give_item": "item_music_box", "energy": 0, "hunger": 0, "money": 50, "msg": "你抢先拿到了八音盒，对方为避免争端支付了部分现金。"},
                {"give_item": "item_music_box", "energy": 0, "hunger": 0, "money": -10, "msg": "对方在暗中对你进行了物理干扰。你衣物受损，掉落了少量现金，但保住了八音盒。"}
            ]
        }
    },
    {
        "id": "ev_h1_w1",
        "title": "致命的生锈钢筋",
        "desc": "塔吊在作业区域上方违规运行。一捆生锈的钢筋发生松脱，数根铁条向你所在的位置坠落。",
        "options": [
            {
                "text": "立即向侧方翻滚并寻找掩体",
                "outcomes": [
                    {"give_wound": None, "energy": -5, "hunger": 0, "money": 15, "msg": "你成功躲避了坠落物。在掩体后方，你收集了部分散落的废铁并将其出售。"},
                    {"give_wound": "w_health_1", "energy": -10, "hunger": 0, "money": 10, "msg": "避让不及，钢筋划破了你的表皮组织。工头支付了10元作为医疗补贴。"}
                ]
            },
            {
                "text": "使用手中的建筑木板进行物理格挡",
                "outcomes": [
                    {"give_wound": None, "energy": -10, "hunger": 0, "money": 30, "msg": "木板吸收了冲击力而碎裂。你以此为由向包工头申请了30元安全补偿金。"},
                    {"give_wound": "w_health_1", "energy": 0, "hunger": 0, "money": 0, "msg": "木板断裂，附带铁锈的钢筋划破了小臂表皮，出现出血与局部炎症症状。"}
                ]
            },
            {
                "text": "快速移动，将位于坠落轨迹上的经纬仪推开",
                "outcomes": [
                    {"give_wound": None, "energy": -15, "hunger": 0, "money": 80, "msg": "仪器未受损。包工头对避免了高额设备损失表示认可，发放了80元现金奖励。"},
                    {"give_wound": "w_health_1", "energy": -15, "hunger": 0, "money": -20, "msg": "钢筋击中了你和仪器。仪器受损，你遭受了开放性创伤，并被扣除了20元工钱作为惩罚。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "预判钢筋的坠落轨迹与反弹角度，徒手接住弹起的铁条",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": -5, "hunger": 0, "money": 100, "msg": "动作精准，未受物理伤害。你将截获的废铁出售获取了资金，周围工友对你的行为表示了惊讶。"},
                {"give_wound": "w_health_1", "energy": -10, "hunger": 0, "money": 20, "msg": "轨迹预判产生偏差，肩部软组织遭到切割。你仅获得了20元工伤补偿。"}
            ]
        }
    },
    {
        "id": "ev_h1_w2",
        "title": "刺鼻的黄色粉尘",
        "desc": "爆破作业释放了高浓度的刺激性黄色粉尘。工头未发放劳保防护面罩，要求工人使用日常毛巾遮挡口鼻继续搬运作业。",
        "options": [
            {
                "text": "撕裂衣物布料并用水浸湿，覆盖口鼻区域",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": -10, "money": 20, "msg": "湿布过滤了部分粉尘，你维持了作业状态，超额完成了搬运量并获取了相应报酬。"},
                    {"give_wound": "w_health_2", "energy": 0, "hunger": -5, "money": 10, "msg": "过滤效果不足，呼吸道黏膜受到刺激引发炎症反应。你获得了10元基础补贴。"}
                ]
            },
            {
                "text": "屏住呼吸，在无防护状态下进行短时间高强度冲刺搬运",
                "outcomes": [
                    {"give_wound": None, "energy": -15, "hunger": 0, "money": 40, "msg": "凭借肺活量优势，你在规定时间内完成了核心任务，获得了进度奖金。"},
                    {"give_wound": "w_health_2", "energy": 0, "hunger": 0, "money": 0, "msg": "闭气时间超出极限，大量粉尘吸入导致呼吸道感染及短暂性缺氧晕厥。"}
                ]
            },
            {
                "text": "离开作业区，前往废料库寻找废弃的防毒面具",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": -5, "money": 70, "msg": "防护设备功能正常。你免受粉尘干扰，包揽了高薪工作区块，获取了最高档报酬。"},
                    {"give_wound": "w_health_2", "energy": -10, "hunger": 0, "money": -15, "msg": "橡胶老化导致面具密封失效。你遭受了粉尘伤害，并因擅自拿取物品被罚款15元。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "分析粉尘沉降的物理规律，在气流低谷区建立安全通道并指挥撤离",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": -5, "hunger": 0, "money": 90, "msg": "撤离有序进行，未出现人员伤亡。工头为避免安全审查，发放了90元封口费。"},
                {"give_wound": "w_health_2", "energy": -5, "hunger": 0, "money": 15, "msg": "气流分析存在误差，你作为领头者吸入了高浓度粉尘，呼吸系统受损。仅获得了15元医疗补偿。"}
            ]
        }
    }
],

    "health_2": [
    {
        "id": "ev_h2_k1",
        "title": "破损的高档生鲜",
        "desc": "一个装满进口海鲜的泡沫箱在传送带上破裂，几只昂贵的帝王蟹掉了出来。监控刚好拍不到这里，几个老分拣员正准备偷偷往自己衣服里塞。",
        "options": [
            {
                "text": "出声制止并挡在包裹前护住货物",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -8, "hunger": 0, "money": -10, "msg": "你制止了哄抢并上报主管。被推搡了几下后，你收到了工友冷漠的视线，主管在登记时并未抬头。"},
                    {"give_wound": None, "karma": 8, "energy": -15, "hunger": 0, "money": -30, "msg": "哄抢并未停止。工友们在事后清点时将包装残骸踢到你的工位旁，你被判定为主要责任人，从工资卡里扣除了赔偿金。"}
                ]
            },
            {
                "text": "装作没看见，默默低头干自己的活",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "你避开了监控盲区，继续分拣普通包裹。混乱很快平息，你维持了原有的打卡记录。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 15, "msg": "货损通报下发，全组扣除当晚绩效。下班时，有人往你的储物柜里塞了15块钱纸币，你将其收进口袋。"}
                ]
            },
            {
                "text": "趁乱踢走一只最大的螃蟹藏进编织袋",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 70, "msg": "你将那只海鲜装入黑色塑料袋。下班后，后街的餐馆老板称重后给你结清了现金。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 15, "msg": "挣扎的甲壳划破了编织袋的伪装。为了避免过安检时被查，你只能在小巷里将其低价处理给了拾荒者。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "察觉主管在暗中观察，大声演一出“拾金不昧”",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 50, "msg": "你察觉到二楼百叶窗后的视线。你的制止行为被记录在案，主管在核对耗损后，向你的账户下发了五十元奖励。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 40, "msg": "主管记录了你的行为，但在评语中打上了刻意表现的标签。你拿到了一笔数额被削减的奖金。"}
            ]
        }
    },
    {
        "id": "ev_h2_k2",
        "title": "累倒的临时工老李",
        "desc": "凌晨三点，旁边的临时工老李突然捂着胸口倒在卸货区，脸色惨白。他的分拣任务堆积如山，如果完不成，不仅拿不到今晚的工钱，还会面临超额罚款。",
        "options": [
            {
                "text": "咬紧牙关，连带他的份额一起分拣",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -12, "hunger": 0, "money": 0, "msg": "你处理了两个人的计件份额。老李苏醒后被送往分流室，你的肌肉因乳酸堆积产生钝痛，但计单上保留了他的名字。"},
                    {"give_wound": None, "karma": 8, "energy": -20, "hunger": -10, "money": 0, "msg": "堆积的货物超出了单人处理的物理极限。你在高强度重复动作中出现了低血糖症状，未能完成全部份额。"}
                ]
            },
            {
                "text": "停下手里的活，跑去帮他找厂医",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "厂医的介入让老李恢复了意识。他随后被解除了劳务合同，你停止分拣的这段时间未被计入工时。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 25, "msg": "线长拦住你并塞来几张钞票。老李被两名保安架出装卸区，你回到传送带前继续工作。"}
                ]
            },
            {
                "text": "趁机偷偷把他的计件条贴到自己的货上",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 65, "msg": "你将他的条码替换成自己的。系统记录下了极高的单人处理量，老李被抬走时，你的账户余额发生了变动。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 15, "msg": "条码覆盖的行为被线长发现。你被判定为违规计件，多出的份额被系统作废。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "察觉线长想借机开除老李赖账，直接报警要求劳动监察",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 80, "msg": "你点破了线长试图以旷工为由拒付工资的打算。线长办理了老李的结算，并在私下转给你一笔费用以平息事态。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 60, "msg": "线长将几张钞票塞进你的口袋，随后让人强行把老李拖离现场。你收下了钱，回到机器的轰鸣声中。"}
            ]
        }
    },
    {
        "id": "ev_h2_p1",
        "title": "爆仓的传送带",
        "desc": "物流高峰期分拣中枢突然卡顿，重达几十斤的大件包裹从传送带上堆叠砸下。如果不出手干预，整条线都会陷入物理瘫痪。",
        "options": [
            {
                "text": "凭借蛮力强行推开卡死的核心齿轮区",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -10, "hunger": 0, "money": -5, "msg": "你切入了包裹堆积的承重点将其强行推开。履带恢复运转，你摸清了卡槽的物理结构，工服的肩部被磨破。"},
                    {"give_wound": None, "prof": 20, "energy": -15, "hunger": -20, "money": -30, "msg": "强行推挤疏通耗费了大量体力。你在这个过程中找到了履带的轴心规律，但丢失了防滑手套，伴随严重的饥饿感。"}
                ]
            },
            {
                "text": "尝试违规调整变频器的控制参数",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "你修改了变频参数，传送带的转速重新匹配了包裹下落的频率。你记录下了这组更高效的数值。"},
                    {"give_wound": None, "prof": -10, "energy": 12, "hunger": 0, "money": 0, "msg": "参数失调导致传送带电控系统保护性锁死。你在等待维修人员重启的期间，获得了站立休息的时间。"}
                ]
            },
            {
                "text": "避开拥堵区，躲在角落让别人去解决",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 15, "hunger": 0, "money": 40, "msg": "流水线进入了三十分钟的故障停摆状态。你待在吸烟区的监控死角，保留了当晚的底薪并恢复了体力。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 15, "msg": "你在角落等待故障排除。错过了实操处理的机会，只在地上捡到了其他工人掉落的几枚硬币。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "找出系统代码漏洞，精准切断拥堵源头的分流阀",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 45, "msg": "你切断了导致反馈延迟的后台分流阀。系统瞬间恢复流畅，主管在终端确认了你的操作，并发放了技术处理津贴。"},
                {"give_wound": None, "prof": 0, "energy": 18, "hunger": 0, "money": 0, "msg": "切断阀门后，系统内存溢出导致必须执行硬重启。你在漫长的进度条加载期间靠在货架上恢复了心力。"}
            ]
        }
    },
    {
        "id": "ev_h2_p2",
        "title": "错乱的跨省货单",
        "desc": "一批发往西北的大件货物被机器贴错了条形码。如果不立刻重新扫描并手动归类，整批货都会发往南方。",
        "options": [
            {
                "text": "按规章制度一件件重新扫码搬运归位",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -12, "hunger": 0, "money": -15, "msg": "你手动将这批货物重新扫描并归类到正确区域。高强度的复现让你记住了跨省编码规则，但扫描枪在磕碰中损坏。"},
                    {"give_wound": None, "prof": 20, "energy": -20, "hunger": 0, "money": -35, "msg": "重新搬运耗费了远超预期的时间。你熟悉了这片货道的地形，但在考勤系统中被登记为作业超时。"}
                ]
            },
            {
                "text": "凭记忆和包装特征进行盲分",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "你根据包装特征进行快速分配，没有触发系统的二次校验警报。你对大件货物的盲分效率得到了提升。"},
                    {"give_wound": None, "prof": -10, "energy": 0, "hunger": -20, "money": 0, "msg": "盲分导致目的站复核时出现大量错误。你被迫将货物重新拉回滑道返工，徒增了体能消耗与饥饿感。"}
                ]
            },
            {
                "text": "直接撕掉标签，把责任留在上一道工序",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 55, "msg": "标签缺失导致责任追溯到上一环的打包团队。对方负责人私下转给你一笔费用，你没有报告真实的故障点。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 15, "msg": "撕毁标签导致货物进入无主滞留区。你在等待处理方案时，从自动贩卖机下摸到了几枚硬币。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "找出PDA算法缺陷，批量修改底层路由参数",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 60, "msg": "你通过终端批量覆写了该批次的路由参数。纠错程序瞬间完成，你获得了系统分配给纠错环节的绩效费。"},
                {"give_wound": None, "prof": 0, "energy": 20, "hunger": 0, "money": 0, "msg": "批量修改触发了防篡改保护，订单转入人工复核池。你利用这个空档避开摄像头，恢复了部分精力。"}
            ]
        }
    },
    {
        "id": "ev_h2_w1",
        "title": "溜坡的液压叉车",
        "desc": "一辆满载着实木家具的液压叉车突然失去制动，正朝着你所在的分拣滑道倒退溜坡，庞大的阴影覆盖了作业区。",
        "options": [
            {
                "text": "立刻抛下手中的包裹向侧面翻滚躲避",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 25, "msg": "你在叉车撞击前翻滚到了安全区。从滑道上掉落的物品散落一地，你顺手拿走了其中散落的几张零钞。"},
                    {"give_wound": "w_health_contusion", "energy": 0, "hunger": 0, "money": 10, "msg": "叉车的尾部配重铁擦过了你的小腿外侧。毛细血管大面积破裂形成血肿，线长在事后登记时划拨了10元的医疗补偿。"}
                ]
            },
            {
                "text": "搬起旁边的重型铁质托盘强行塞入车轮",
                "outcomes": [
                    {"give_wound": None, "energy": -5, "hunger": 0, "money": 60, "msg": "铁托盘成功卡入底盘制动了车轮，地面留下长长的摩擦焦痕。实木家具未受损，主管下发了事故拦截奖金。"},
                    {"give_wound": "w_health_contusion", "energy": 0, "hunger": 0, "money": 0, "msg": "托盘未能卡住车轮，反弹的金属边角重击了你的肩胛骨。钝器挫伤让你失去平衡，叉车依然撞毁了货架。"}
                ]
            },
            {
                "text": "冲到叉车后方用身体抵住缓冲垫增加阻力",
                "outcomes": [
                    {"give_wound": None, "energy": -10, "hunger": 0, "money": 110, "msg": "你用后背抵住缓冲垫增加了阻力，叉车在履带边缘停下。高净值货物免于损毁，财务结算了极高的抢险补贴。"},
                    {"give_wound": "w_health_contusion", "energy": 0, "hunger": 0, "money": -30, "msg": "叉车的重量将你直接撞倒。你跌落在水泥地面上，工厂在后续定责中将部分货损折旧算入了你的工资扣款。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "察觉驾驶员反应迟钝，投掷撬棍破坏制动液压管",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 120, "msg": "撬棍精准击穿了液压制动管路。车辆瘫痪，驾驶员为了防止交警介入测试酒精，交出了身上携带的全部现金。"},
                {"give_wound": "w_health_contusion", "energy": 0, "hunger": 0, "money": 15, "msg": "撬棍在受力时弹起，击中了你的腹部软组织。叉车最终停滞，你捂着淤青的腹部拿到了基础的工伤补助。"}
            ]
        }
    },
    {
        "id": "ev_h2_w2",
        "title": "碎裂的工业玻璃",
        "desc": "一个贴着易碎标签的木箱在传送带上破裂，大量锋利厚重的工业玻璃碎片倾泻在你的工位周围。",
        "options": [
            {
                "text": "使用扫把缓慢地进行地面清理",
                "outcomes": [
                    {"give_wound": None, "energy": -5, "hunger": 0, "money": 20, "msg": "缓慢的清扫导致了该段滑道的拥堵。你没有被划伤，并在废墟中拾取到了几张随包装掉落的钞票。"},
                    {"give_wound": "w_health_strain", "energy": 0, "hunger": 0, "money": 10, "msg": "持续的弓腰姿势加剧了腰椎肌肉的张力。肌肉纤维产生拉伤，你完成了清理，仅获得了正常的出勤记录。"}
                ]
            },
            {
                "text": "戴上单薄的棉手套强行徒手搬运残骸",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 55, "msg": "你用极快的速度徒手移除了大块残骸。流水线迅速恢复，计件系统重新开始高速运转，你的当日产出达标。"},
                    {"give_wound": "w_health_strain", "energy": 0, "hunger": 0, "money": 0, "msg": "残骸在受力不均时断裂。你在紧急扭转躯干躲避锋利边缘时，腰背部肌肉受到瞬间的超限拉扯，产生了严重的拉伤。"}
                ]
            },
            {
                "text": "穿戴胶鞋直接将碎片暴力踢进废料坑",
                "outcomes": [
                    {"give_wound": None, "energy": -8, "hunger": 0, "money": 95, "msg": "粗暴的物理清理节省了大量时间。滑道在最短时间内恢复通畅，系统判定该区域处理效率优秀，下发了绩效奖金。"},
                    {"give_wound": "w_health_strain", "energy": 0, "hunger": 0, "money": -20, "msg": "履带的转动导致你失去重心。你跌倒在滑道边缘，背部肌肉受到扭伤，监控记录下了这种违反安全守则的行为并处以罚金。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "认出这批货属于违规私收件，向线长索要清理费",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 100, "msg": "你指出了该无标货物属于走私件的特征。线长制止了你的清理工作，安排其他人接手，并向你转入了一笔保密费。"},
                {"give_wound": "w_health_strain", "energy": 0, "hunger": 0, "money": 15, "msg": "线长为了掩盖货物来源强行将你推开。你在退后时扭伤了背部，最终只收到了他以个人名义给出的少量医药费。"}
            ]
        }
    },
    {
        "id": "ev_h2_i1",
        "title": "退件盲盒",
        "desc": "履带的齿轮绞碎了一个积压的退件盲盒，滚落出一个带有裂痕的星空投影灯。在这个充满探照灯和机械轰鸣的昏暗车间里，它散发着微弱的光源。",
        "options": [
            {
                "text": "避开监控的角度，把它塞进工服的内兜里",
                "outcomes": [
                    {"give_item": "item_star_projector", "energy": -5, "hunger": 0, "money": -15, "msg": "你避开了摄像头的监控范围将其藏好。延误的几分钟被系统记录并扣减了基础工时，但你带走了这件物品。"},
                    {"give_item": "item_star_projector", "energy": 0, "hunger": -10, "money": -40, "msg": "金属探测门发出了警报。保安扣留了你，你以个人携带物为由缴纳了一笔未经登记的罚款，才获准将其带出。"}
                ]
            },
            {
                "text": "按报废流程处理，试着找线长通融拿走",
                "outcomes": [
                    {"give_item": "item_star_projector", "energy": 0, "hunger": 0, "money": 0, "msg": "线长正专注于核对账目，示意你按报废流程自行处理废品。你顺理成章地将这个物品收入了自己的背包。"},
                    {"give_item": None, "energy": 0, "hunger": 0, "money": -25, "msg": "线长拒绝了通融，并将破损物直接踩碎踢进了垃圾桶。你被以扰乱作业为由记录，夜班津贴被取消。"}
                ]
            },
            {
                "text": "拆解里面的铜线和主板作为废品出售",
                "outcomes": [
                    {"give_item": None, "energy": 0, "hunger": 0, "money": 60, "msg": "你拆解了内部完好的铜线与主板。下班后，你在废品回收站完成了称重，换取了对应的现金收入。"},
                    {"give_item": None, "energy": 0, "hunger": 0, "money": -15, "msg": "尖锐的元件边缘切断了绝缘手套的防护层。拆解后的废件被判定为不合格，你还需自费购买新的劳保手套。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "发现台账上的数量漏洞，要求质检员将其划入损耗",
            "outcomes": [
                {"give_item": "item_star_projector", "energy": 0, "hunger": 0, "money": 40, "msg": "你点出了退件台账上的数量漏洞。质检员迅速修改了损耗记录将该物品划归给你，并补充了一笔费用。"},
                {"give_item": "item_star_projector", "energy": 0, "hunger": 0, "money": -20, "msg": "质检员将物品推向你，但在随后的系统操作中为你添加了一条操作不规范的记录。你拿到了物品，底薪遭到扣除。"}
            ]
        }
    }
],
"health_3": [
    {
        "id": "ev_h3_k1",
        "title": "磨损的生命线",
        "desc": "狂风中，旁边年轻学徒的主安全绳已被大厦边缘的锐角磨断了一半。工头为了控制成本拒绝更换设备，绳子即将到达物理断裂临界点。",
        "options": [
            {
                "text": "大声呼喊让他停下，分出自己的副绳给他挂上",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -15, "hunger": 0, "money": -10, "msg": "你分出了副绳。承担两人的拉力增加了体能消耗，进度延误导致工时费被扣除，学徒安全回到了地面。"},
                    {"give_wound": None, "karma": 8, "energy": -25, "hunger": 0, "money": -40, "msg": "你分出了副绳。监控室记录了半空中的作业停滞，工头以违反操作规范为由下达了针对两人的罚款单。"}
                ]
            },
            {
                "text": "趁着吊篮摇晃，用绝缘胶带去帮他缠绕加固",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "胶带在极限风速中完成了临时加固，绳索撑过了当天的作业周期。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 30, "msg": "胶带未能承受拉力，学徒坠落导致下肢骨折。工头支付了封口费以掩盖设备老化的事实。"}
                ]
            },
            {
                "text": "拍下磨损绳索的照片，发给工头索要违规作业封口费",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 160, "msg": "账户里多了一笔封口费转账。学徒在作业中没有坠落，安全绳的隐患依然存在。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 30, "msg": "工头发放了少量的跑腿费作为打发，并在通讯频道里记录了你的违规动作。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "察觉到工头对安监局突击检查的顾忌，编造巡视组正在上楼的谎言",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 100, "msg": "工头调度了全新的安全绳进行替换。隐患解除，你额外收到了一笔信息咨询费。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 150, "msg": "工头核实了情况，但为了防止你实际举报而支付了转账。设备未能更换，学徒完成了作业。"}
            ]
        }
    },
    {
        "id": "ev_h3_k2",
        "title": "穹顶的现钞",
        "desc": "在安装顶层公寓的单向玻璃时，室内一名醉酒的业主正往窗台外的缝隙里塞入大面额现钞，注视着外部工人在狂风中靠近边缘的举动。",
        "options": [
            {
                "text": "抓住试图靠近边缘捡钱的工友的安全带",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -10, "hunger": 0, "money": -15, "msg": "工友停止了危险动作。作业进度被延误，你垫付了工头开出的违约罚单。"},
                    {"give_wound": None, "karma": 8, "energy": -25, "hunger": 0, "money": -50, "msg": "业主进行了恶意投诉。公司下发了罚款，工友留在了安全的作业区域内。"}
                ]
            },
            {
                "text": "无视散落的现钞，继续进行玻璃的对位安装",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "玻璃安装流程按标准完成。作业期间没有发生任何意外。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 40, "msg": "风向改变，几张钞票贴在了面罩上。你取下这些钱币并放入了口袋。"}
                ]
            },
            {
                "text": "解开防坠器挂钩，在吊篮边缘做出危险动作以索要打赏",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 200, "msg": "危险的边缘动作引起了业主的兴趣。更多的外币从窗缝中塞出，你将其收集。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 40, "msg": "动作失去平衡导致轻微扭伤。业主拉上了窗帘，你只捡到了散落的几张零钞。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读取对方由于企业破产产生的应激心理，用口型复述涉密财务数据",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 150, "msg": "对方交出了整个钱包的内容以求保密。你拿到了现金，并将其分发给了吊篮里的工友。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 180, "msg": "对方支付了高额的封口费要求你离开视线。你收下了转账，退回了标准作业区。"}
            ]
        }
    },
    {
        "id": "ev_h3_p1",
        "title": "倾斜的重型幕墙",
        "desc": "持续的切变风使重达半吨的幕墙玻璃偏离了导轨外侧。如果未能在限定时间内复位，玻璃将发生坠落并砸向下方街区。",
        "options": [
            {
                "text": "依靠躯干发力，强行将玻璃推回正轨方向",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -15, "hunger": 0, "money": -15, "msg": "玻璃复位成功。你掌握了高空强风阻力的应对技巧，体力严重透支。"},
                    {"give_wound": None, "prof": 20, "energy": -25, "hunger": 0, "money": -40, "msg": "强行推入导致玻璃边缘出现刮花。你被扣除了材料折损费，肌肉处于拉伤边缘。"}
                ]
            },
            {
                "text": "计算风切变的周期律，等待反向风力介入时进行对接",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "对接顺利完成。你利用气象规律优化了高空作业流程，熟练度上升。"},
                    {"give_wound": None, "prof": -10, "energy": 15, "hunger": 0, "money": 0, "msg": "风向改变未如预期，玻璃彻底偏离导轨悬空。在等待起重机重新吊装的数小时内，你待在原地恢复了些许体力。"}
                ]
            },
            {
                "text": "割断引导绳，使玻璃脱离吊篮范围以规避坠毁风险",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 120, "msg": "玻璃坠入下方的废料区粉碎。你回收了残存的铝制框架，转卖获得了现金。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 40, "msg": "玻璃坠毁导致项目全面停工整顿。你损失了计件工资，仅领取到最低的误工补偿。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "确认图纸设计的导轨卡扣存在容错缺陷，使用工具破坏阻碍点强行入轨",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 100, "msg": "物理破坏解决了设计失误。幕墙成功安装，工程师核实后向你支付了现场技术顾问费。"},
                {"give_wound": None, "prof": 0, "energy": 25, "hunger": 0, "money": 0, "msg": "卡扣彻底断裂，责任被归咎于设计院的图纸问题。在等待新配件的过程中，你获得了较长的睡眠时间。"}
            ]
        }
    },
    {
        "id": "ev_h3_p2",
        "title": "锁死的卷扬机",
        "desc": "吊篮上升至中段时，卷扬机电机因老化烧毁并卡死。应急手动释放阀存在深度锈蚀，吊篮失去升降能力，悬挂在半空。",
        "options": [
            {
                "text": "攀爬至吊篮外侧，手动拆卸处于高温状态的电机外壳",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -12, "hunger": 0, "money": -15, "msg": "故障被物理排除。你熟悉了该型号电机的内部构造，手部被高温金属烫伤并支付了药费。"},
                    {"give_wound": None, "prof": 20, "energy": -30, "hunger": 0, "money": -50, "msg": "排障过程中维修工具掉落。公司按原价扣除了工具赔偿金，你在高空寒风中耗尽了体力。"}
                ]
            },
            {
                "text": "拆解对讲机电池，尝试对电机的备用电路板进行短接",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "备用电路被激活，吊篮恢复下降能力。你的电气实操经验得到了有效提升。"},
                    {"give_wound": None, "prof": -10, "energy": 0, "hunger": -25, "money": 0, "msg": "短接引发了局部电路烧毁。你只能在原地等待消防队的绳降救援，体表温度持续流失。"}
                ]
            },
            {
                "text": "停止所有尝试，等待项目部呼叫外部救援",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 130, "msg": "救援队在四小时后完成了转移。你获得了公司按规定发放的高空被困补贴。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 35, "msg": "漫长的等待导致当天的作业量归零。你损失了计件工资，仅收到微薄的安抚费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "辨识出电机金属疲劳的声响特征，精准敲击被卡住的隐藏释能齿轮",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 120, "msg": "物理敲击解除了齿轮死锁。吊篮平稳迫降，工头支付了设备抢修的专项奖金。"},
                {"give_wound": None, "prof": 0, "energy": 30, "hunger": 0, "money": 0, "msg": "齿轮虽未解开，但确认了目前的悬挂状态具备结构安全性。你在吊篮内睡眠直到救援抵达，恢复了精力。"}
            ]
        }
    },
    {
        "id": "ev_h3_w1",
        "title": "气象切变",
        "desc": "未预警的强阵风切变席卷了建筑外立面。吊篮失去配重平衡，向着坚硬的水泥幕墙发生不受控的摆动。",
        "options": [
            {
                "text": "抱紧吊篮中央的承重铁柱，维持低姿态等待撞击",
                "outcomes": [
                    {"give_wound": None, "energy": -5, "hunger": 0, "money": 30, "msg": "吊篮擦过墙壁边缘。你规避了直接撞击，收到了项目部下发的极端天气抚恤金。"},
                    {"give_wound": "w_health_crush", "energy": -10, "hunger": 0, "money": 15, "msg": "吊篮正面撞击大楼外墙。金属变形导致你的胸腔受到猛烈挤压，拿到了基础的医药费。"}
                ]
            },
            {
                "text": "移动至边缘，解开重型建材的固定扣使其掉落以减轻惯性",
                "outcomes": [
                    {"give_wound": None, "energy": -15, "hunger": 0, "money": 90, "msg": "减轻载荷使吊篮恢复了平衡。避免了人员伤亡，你获得了抢险奖金。"},
                    {"give_wound": "w_health_laceration", "energy": -10, "hunger": 0, "money": -10, "msg": "建材在强风中破裂，碎片切开了防护服。你受到了切割伤，并被倒扣了材料损失费。"}
                ]
            },
            {
                "text": "在撞击瞬间跃出吊篮，利用安全绳荡入大厦内部的敞开楼层",
                "outcomes": [
                    {"give_wound": None, "energy": -25, "hunger": 0, "money": 200, "msg": "物理机动让你进入了安全区域，并拉住了吊篮的副绳。公司发放了全额的救场奖励。"},
                    {"give_wound": "w_health_crush", "energy": -15, "hunger": 0, "money": -40, "msg": "风阻计算出现偏差，躯干撞击在墙体边缘。骨骼发生轻微断裂，且需承担安全绳的折损费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "分析建筑立面的空气动力学特征，引导人员躲入外墙结构形成的风阻盲区",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": -5, "hunger": 0, "money": 180, "msg": "人员避开了最强的风力冲击。项目经理核实了抢险过程，下发了现金嘉奖。"},
                {"give_wound": "w_health_laceration", "energy": -10, "hunger": 0, "money": 20, "msg": "气流产生不可预测的紊乱，飞扬的碎石划开了表皮。指挥降低了整体伤亡，你领取了部分补偿金。"}
            ]
        }
    },
    {
        "id": "ev_h3_w2",
        "title": "断裂的承重索",
        "desc": "吊篮左侧的主承重钢缆发生断裂，整体结构瞬间倾斜至危险角度。工具与零散建材开始向外侧滑落。",
        "options": [
            {
                "text": "将安全锁扣固定在大楼外壁的预埋件上，脱离吊篮",
                "outcomes": [
                    {"give_wound": None, "energy": -5, "hunger": 0, "money": 35, "msg": "吊篮被副绳拉停，你悬挂在墙体外侧等待救援。安全事故压惊费发放到账。"},
                    {"give_wound": "w_health_crush", "energy": -10, "hunger": 0, "money": 10, "msg": "倾覆的建材在滑落时击中了下肢。你遭受了钝器挤压伤，领取了少量工伤费。"}
                ]
            },
            {
                "text": "向倾斜的高处移动，利用躯体重量压住另一侧的平衡点",
                "outcomes": [
                    {"give_wound": None, "energy": -15, "hunger": 0, "money": 100, "msg": "配重操作延缓了吊篮的坠落，为塔吊驾驶员争取了制动时间。你获得了设备挽救悬赏。"},
                    {"give_wound": "w_health_crush", "energy": -10, "hunger": 0, "money": -20, "msg": "倾斜角度过大导致滑倒，被堆叠的钢管压制在角落。内脏受压，被认定为操作不当扣除了费用。"}
                ]
            },
            {
                "text": "抓住护栏，拉住即将滑脱的副保险绳卡扣",
                "outcomes": [
                    {"give_wound": None, "energy": -25, "hunger": 0, "money": 220, "msg": "物理拉力阻止了卡扣的彻底脱落。整体设备与人员得到挽救，财务核发了奖金。"},
                    {"give_wound": "w_health_laceration", "energy": -15, "hunger": 0, "money": -30, "msg": "摩擦力撕裂了手套与表皮组织。坠落未能完全阻止，你面临深层割伤与公司的索赔。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "感知上方塔吊司机的应激状态，通过对讲机下达强制接管操作指令",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": -5, "hunger": 0, "money": 180, "msg": "冷静的指令使司机恢复了操作逻辑，塔吊回拉成功。司机私下向你进行了转账。"},
                {"give_wound": "w_health_crush", "energy": -10, "hunger": 0, "money": 30, "msg": "司机操作失误，吊篮发生二次撞击。你受了挤压伤，但提前预警降低了损失，领取了补偿。"}
            ]
        }
    },
    {
        "id": "ev_h3_i1",
        "title": "外机的遗落物",
        "desc": "在清理套房外侧的幕墙时，发现下方狭窄的空调外机平台上放置着一把高倍距望远镜。由于距离过远，常规伸手无法触及。",
        "options": [
            {
                "text": "解开主安全绳，探出身体尝试获取该物品",
                "outcomes": [
                    {"give_item": "item_binoculars", "energy": -15, "hunger": 0, "money": -15, "msg": "躯体平衡保持稳定，你拿到了望远镜。工时费因违规操作被扣除。"},
                    {"give_item": "item_binoculars", "energy": -30, "hunger": 0, "money": -50, "msg": "失去重心的瞬间导致安全锁死锁。工头开出了违规罚单，你耗费了大量体力才返回吊篮，护住了物品。"}
                ]
            },
            {
                "text": "使用带有挂钩的加长伸缩杆，尝试勾住望远镜的边缘",
                "outcomes": [
                    {"give_item": "item_binoculars", "energy": 0, "hunger": 0, "money": 0, "msg": "操作平稳，望远镜被完好地收回吊篮内部。"},
                    {"give_item": None, "energy": -10, "hunger": 0, "money": -30, "msg": "施力不当导致望远镜坠落受损。你承担了由于高空坠物造成的部分车辆维修赔偿。"}
                ]
            },
            {
                "text": "敲击玻璃联系室内人员，告知物品遗落并等待处理",
                "outcomes": [
                    {"give_item": None, "energy": 0, "hunger": 0, "money": 140, "msg": "对方取回物品，并支付了一定金额的现金作为寻物报酬。"},
                    {"give_item": None, "energy": 0, "hunger": 0, "money": -25, "msg": "对方指控你试图窃取私人物品并向物业投诉。你遭到了罚款处理。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读取室内人员对该物品残留的废弃情绪，提出负责清理平台杂物",
            "outcomes": [
                {"give_item": "item_binoculars", "energy": 0, "hunger": 0, "money": 100, "msg": "对方默许了清理行为，并支付了清洁费。你获得了望远镜及额外报酬。"},
                {"give_item": "item_binoculars", "energy": 0, "hunger": 0, "money": -20, "msg": "对方同意清理，但向公司举报了保洁流程问题。你缴纳了罚款，保留了物品。"}
            ]
        }
    }
],
"health_4": [
    {
        "id": "ev_h4_k1",
        "title": "疲惫的信号工",
        "desc": "通过对讲机和望远镜，你发现下方的信号工已经连续站立了36小时，正处于明显的嗜睡状态。他刚刚给出了一个存在严重误差的降落手势，如果照做，建材大概率会受损，但他也会被直接开除。",
        "options": [
            {
                "text": "在对讲机里大声喝止，要求其清醒后重新打手势",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -10, "hunger": 0, "money": -20, "msg": "你及时制止了他。虽然因为操作延误被工头在频道里斥责并扣除部分底薪，但他保住了这份工作。"},
                    {"give_wound": None, "karma": 8, "energy": -30, "hunger": 0, "money": -60, "msg": "他惊醒后手忙脚乱，导致吊装严重超时。工头将大部分罚款算在了你的头上，你感到身心疲惫。"}
                ]
            },
            {
                "text": "越过信号工的指令，依靠目测距离进行盲降操作",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "货物平稳落地。信号工免于事故追责，在无线电里低声向你表达了谢意。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 40, "msg": "货物安全降落，但工头在监控中发现了信号工的失职。对方被当场辞退，工头将其半天的工资划给了你。"}
                ]
            },
            {
                "text": "按照他的手势继续下放，任由建材砸向预制板",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 160, "msg": "建材受损。信号工被要求全额赔偿并辞退，你作为免责方拿到了常规绩效和额外的安全排查费。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 40, "msg": "货物受损引发了工头的愤怒。虽然主要责任不在你，但也连带扣除了你当天的部分底薪。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "察觉到工头借机裁员的意图，切断公有频道，使用私频引导他完成修正",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 100, "msg": "危机被无声掩盖。工头未能抓到把柄，只能按流程发放了高难度吊装的奖金。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 130, "msg": "工头发现了你们的私下沟通。他强行塞给你一笔钱要求作证信号工违规，你收下钱，并在暗中补偿了被辞退的对方。"}
            ]
        }
    },
    {
        "id": "ev_h4_k2",
        "title": "驾驶座下的信封",
        "desc": "在狭小的操作舱里清理油污时，你摸到了一个用绝缘胶带固定在座椅底部的厚信封。里面装有大量现金，符合工地前任司机向安检员行贿的常规数额。",
        "options": [
            {
                "text": "在交接班时，将信封原封不动地上交给项目部",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -12, "hunger": 0, "money": -25, "msg": "你将现金上交。项目经理进行了例行表扬，你因交接延误损失了部分计件工资。"},
                    {"give_wound": None, "karma": 8, "energy": -35, "hunger": 0, "money": -80, "msg": "项目部怀疑你私吞了部分现金。你面临了半天的停工审查，未能拿到任何工钱。"}
                ]
            },
            {
                "text": "装作没看见，把它重新粘回原本的隐蔽角落",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "你避开了工地的利益纠葛。信封继续留在原位，你按部就班地完成了今天的工作。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 50, "msg": "安检员在后续检查中拿走了信封。为了防止你声张，他丢给你几张钞票，你默默将其收下。"}
                ]
            },
            {
                "text": "将信封拆开，把里面的现金转移到自己的外套内兜",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 180, "msg": "你截留了这笔钱。这笔灰色收入显著改善了你近期的生存预算。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 50, "msg": "信封里大部分是印着银行标识的练功券。你只挑出了外面仅有的几张真钞，收入寥寥。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "确认前任司机是被迫顶罪后，将现金连同底册匿名寄给他的家属",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 120, "msg": "你的行为缓解了那个家庭的困境。前任司机的亲属通过地下渠道向你汇入了一笔等额的现金作为报答。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 150, "msg": "邮寄行为留下了线索。项目部为了切断牵连，强行向你支付了一笔高额封口费以买断此事。"}
            ]
        }
    },
    {
        "id": "ev_h4_p1",
        "title": "绞盘的异响",
        "desc": "吊运重型预制板时，老化的绞盘突然发出机械崩裂的声音。货物悬停在半空，承重数据逼近临界值，持续作业有钢缆抽断的风险。",
        "options": [
            {
                "text": "切断电子控制系统，使用手动液压阀缓慢泄压降落",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -15, "hunger": 0, "money": -25, "msg": "你通过手动操作保住了设备与货物，加深了对老旧机械的理解。高强度的拉扯让你的手臂濒临脱力。"},
                    {"give_wound": None, "prof": 20, "energy": -35, "hunger": 0, "money": -70, "msg": "手动泄压耗尽了你的体力，重物落地时发生磕碰。工头扣除了你本月的设备维护津贴。"}
                ]
            },
            {
                "text": "操作起重臂进行钟摆运动，借助惯性将重物荡至临近平台",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "货物准确降落在平台上。你在危机中验证了空间预判与操作技术的有效性。"},
                    {"give_wound": None, "prof": -10, "energy": 0, "hunger": -20, "money": 0, "msg": "惯性计算存在偏差，重物砸坏了平台的边缘护栏。你在紧张与饥饿中未能获得任何技术提升。"}
                ]
            },
            {
                "text": "锁死操作舱门停止作业，向项目部申请专业维修人员登塔处理",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 160, "msg": "项目部妥协并支付了高空危险津贴。你在舱内等待期间获得了资金补偿。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 50, "msg": "维修过程持续了数个小时。你损失了当天的计件工资，仅获得最低的保底底薪。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "捕捉到机械共振的频率，调整转速以避开损坏的齿轮咬合点",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 110, "msg": "机器在特定转速下恢复了平稳。工程师记录了你的操作参数，并向你发放了技术指导费。"},
                {"give_wound": None, "prof": 0, "energy": -25, "hunger": 0, "money": 0, "msg": "货物虽然安全落地，但高度紧张的听觉辨别消耗了大量心力。你在驾驶室里休息了许久。"}
            ]
        }
    },
    {
        "id": "ev_h4_p2",
        "title": "超载的指令",
        "desc": "地面工头为了赶工期，指令你一次性吊起超出安全负载参数的钢架。高空的风速正在增加，一旦失衡，塔吊主体面临折断的风险。",
        "options": [
            {
                "text": "强制解除安全限位器，依靠手动微调在载荷临界点维持平衡",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -20, "hunger": 0, "money": -30, "msg": "你在极限状态下完成了吊装，对载荷分布的感知更加精确。精神透支严重，且被安监系统自动扣除了罚金。"},
                    {"give_wound": None, "prof": 20, "energy": -40, "hunger": 0, "money": -80, "msg": "起重臂发出金属疲劳的摩擦声。巨大的操作压力让你几近虚脱，事后还被迫承担了机械损耗费。"}
                ]
            },
            {
                "text": "停顿片刻，在风速减弱的间隙借助顺风推力完成操作",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "你捕捉到了气流的间隙，利用环境因素完成了操作。恶劣天气下的驾驶熟练度得到提升。"},
                    {"give_wound": None, "prof": -10, "energy": -15, "hunger": 0, "money": 0, "msg": "风向的突然改变导致重物摇摆。你不得不抛除部分配重来维持稳定，在冷风中消耗了心力且白费了时间。"}
                ]
            },
            {
                "text": "制造控制板短路的假象，将重物降落在就近的空地上结束任务",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 150, "msg": "工头接受了设备老化的解释并结算了工钱。你避免了超载风险并节省了体力。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 40, "msg": "维修工检查后排除了设备故障。工头斥责了你的行为，并扣除了该批次吊装的大部分佣金。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "识别出指令中重心配平的常识错误，要求加薪后使用双缆悬吊法操作",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 130, "msg": "你用专业技术否定了外行的指挥。双缆配平顺利完成，你获得了预期的双倍酬劳。"},
                {"give_wound": None, "prof": 0, "energy": 0, "hunger": -30, "money": 0, "msg": "工头拒绝了加价要求。你关闭了操作台进行消极抵抗，在驾驶舱内度过了饥饿的几小时，没有获得收益。"}
            ]
        }
    },
    {
        "id": "ev_h4_w1",
        "title": "刺目的探照灯",
        "desc": "正在下放预制楼板时，隔壁工地的高功率施工探照灯发生偏转，刺目的光源直射入驾驶舱，导致你的视野瞬间丧失。",
        "options": [
            {
                "text": "闭上双眼，拍下操作台上的紧急制动按钮",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 30, "msg": "塔吊在剧烈摇晃后静止。你保住了货物的安全，获得了应急处置的常规奖金。"},
                    {"give_wound": "w_health_tinnitus", "energy": 0, "hunger": 0, "money": 20, "msg": "急刹车的反冲力导致你撞上控制台。头部受到震荡，伴随而来的眩晕感让你难以集中注意力。"}
                ]
            },
            {
                "text": "用手臂遮挡光源，依靠肌肉记忆继续微调下放角度",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 75, "msg": "你在半盲状态下将楼板降至指定坐标。地面验收合格，你获取了特殊环境下的操作提成。"},
                    {"give_wound": "w_health_tinnitus", "energy": 0, "hunger": 0, "money": 0, "msg": "强光刺激叠加高空晃动，引发了内耳前庭失衡。你产生了严重的恶心感，中断了操作。"}
                ]
            },
            {
                "text": "强行注视作业区域，对抗眩光完成楼板的嵌入拼装",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 160, "msg": "你的视觉耐受力撑过了操作期。极小的对接误差让包工头支付了全额的技术津贴。"},
                    {"give_wound": "w_health_tinnitus", "energy": 0, "hunger": 0, "money": -40, "msg": "视线偏差导致楼板擦碰了下方的脚手架。你出现了短暂的视力模糊，并被扣除了材料损坏的赔偿金。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "闭合双眼，利用对空间坐标的记忆在黑暗中完成下放",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 190, "msg": "你依靠纯粹的空间感知完成了重物的对接。现场人员记录了这次操作，你收到了额外的绩效发放。"},
                {"give_wound": "w_health_tinnitus", "energy": 0, "hunger": 0, "money": 30, "msg": "记忆偏差导致下放速度过快。失重感引发了生理性眩晕，你勉强保住了货物，仅拿到基础底薪。"}
            ]
        }
    },
    {
        "id": "ev_h4_w2",
        "title": "驾驶舱的焦烟",
        "desc": "在百米高空，操作舱后方的老化电气控制箱发生短路。刺鼻的黑色烟雾开始充满狭小的空间，而起重机挂钩上仍悬吊着建材。",
        "options": [
            {
                "text": "拿起角落的灭火器进行喷射，并推开舱门驱散烟雾",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 35, "msg": "你控制了火势并稳定了起重臂。项目部记录了这次故障排查，发放了安全处置补贴。"},
                    {"give_wound": "w_health_spinal", "energy": 0, "hunger": 0, "money": 25, "msg": "在狭小空间内扭转身躯取灭火器时，腰椎受到了不正常的扭转挤压。钝痛感限制了你后续的操作。"}
                ]
            },
            {
                "text": "在浓烟中屏住呼吸，优先将悬吊的货物降落至安全区域",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 85, "msg": "你在恶劣环境中完成了吊装。老板对进度未受影响表示满意，发放了奖金。"},
                    {"give_wound": "w_health_spinal", "energy": 0, "hunger": 0, "money": 0, "msg": "为看清仪表，你长时间维持僵硬前倾的坐姿。脊椎承受了过度压迫，诱发了深层的结构性钝痛。"}
                ]
            },
            {
                "text": "徒手扯断燃烧的线束，切断主控板的电源连接",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 170, "msg": "你切断了火源，保全了核心控制模块。设备部主管验收后，向你划拨了现金奖励。"},
                    {"give_wound": "w_health_spinal", "energy": 0, "hunger": 0, "money": -50, "msg": "暴力拆解引发了腰部肌肉的猛烈拉伤。主控板依然受损，你面临着追责与身体的疼痛。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "辨认出深层电路的短路节点，用扳手物理击碎故障的继电器",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 200, "msg": "物理破坏切断了短路源头。你排除了设备隐患，项目部下发了相应的排障费用。"},
                {"give_wound": "w_health_spinal", "energy": 0, "hunger": 0, "money": 40, "msg": "击碎继电器的发力导致腰部受挫。火势虽然停止，但你只能用发放的补助来缓解躯体的疼痛。"}
            ]
        }
    },
    {
        "id": "ev_h4_i1",
        "title": "防坠网上的物件",
        "desc": "在操作舱内作业时，你注意到下方防坠网上挂着一个首饰盒。盒盖已被风吹开，里面是一枚透明的水晶吊坠，表面没有沾染建筑粉尘。",
        "options": [
            {
                "text": "暂停作业并挂上双重安全带，爬出操作舱前往防坠网边缘拾取",
                "outcomes": [
                    {"give_item": "item_crystal_bird", "energy": -10, "hunger": 0, "money": -20, "msg": "你安全返回舱内。因作业中断被扣除了部分底薪，但你拿到了一件未经污损的物品。"},
                    {"give_item": "item_crystal_bird", "energy": -25, "hunger": 0, "money": -60, "msg": "监控记录了你的违规离舱行为。你消耗了体力，被登记了罚款，但将首饰盒收进了口袋。"}
                ]
            },
            {
                "text": "操作塔吊的吊钩，尝试勾住首饰盒的外部挂绳",
                "outcomes": [
                    {"give_item": "item_crystal_bird", "energy": 0, "hunger": 0, "money": 0, "msg": "吊钩精准地挑起了首饰盒并回收到舱门处。你未承担攀爬风险便获得了这件物品。"},
                    {"give_item": None, "energy": -15, "hunger": 0, "money": -30, "msg": "沉重的吊钩碰碎了盒子，吊坠坠入下方的缝隙。你不仅一无所获，还需承担网面破损的维修费。"}
                ]
            },
            {
                "text": "无视该物品，利用风偏造成的监控盲区进行超载吊装作业",
                "outcomes": [
                    {"give_item": None, "energy": 0, "hunger": 0, "money": 140, "msg": "你保持了作业的连续性。违规起吊为你带来了当日的高额超载提成。"},
                    {"give_item": None, "energy": 0, "hunger": 0, "money": -40, "msg": "风切变导致吊物摇摆，险些撞击塔身。你因触发安全警报被扣除了奖金，首饰盒也被风吹落。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "预判项目部的无人机巡查路线，以排查坠物隐患为由下舱清理",
            "outcomes": [
                {"give_item": "item_crystal_bird", "energy": 0, "hunger": 0, "money": 100, "msg": "你以合规的理由获取了物品。主管收到了隐患排查报告，并下发了安全维护奖金。"},
                {"give_item": "item_crystal_bird", "energy": 0, "hunger": 0, "money": -30, "msg": "你的排查理由被工头认定为拖延时间。你遭到了口头警告并被扣减了绩效分，但最终将物品保留。"}
            ]
        }
    }
],
"health_5":[
    {
        "id": "ev_h5_k1",
        "title": "断指的讨薪者",
        "desc": "一个在违规操作中被切断两根手指的工人跪在板房外，哭求你结清他最后半个月的工钱回家治病。大包工头在对讲机里冷冷地命令你‘让他滚’。",
        "options": [
            {
                "text": "关闭对讲机，自掏腰包偷偷塞给他一笔钱让他赶紧走",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -10, "hunger": 0, "money": -30, "msg": "你将自己的钱塞给他。他道谢后离开，你的账户余额减少了，但危机暂时平息。"},
                    {"give_wound": None, "karma": 8, "energy": -20, "hunger": 0, "money": -80, "msg": "包工头得知了你的举动，以管理不力为由扣除了你的当月绩效。你不仅垫付了钱，还承担了连带责任。"}
                ]
            },
            {
                "text": "沉默地站在原地，既不驱赶也不帮忙，任由他在泥水里磕头",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "你没有采取任何行动。工人在泥水中磕头后绝望离开，你保住了全额工资。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 50, "msg": "监工出来将其暴力驱赶，并从他的包里翻出几包香烟塞给你。你收下了这些东西。"}
                ]
            },
            {
                "text": "抓起墙角的橡胶棍，厉声呵斥并带头把他驱离现场",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 160, "msg": "你带头将工人驱离了工地。包工头对你的执行力表示认可，并发放了一笔现金奖励。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 40, "msg": "工人见状迅速逃离。危机轻易解除，包工头仅支付了最基础的驱离跑腿费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读懂大包工头害怕引起群体性事件的隐忧，要挟他拨款安抚",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 120, "msg": "你利用群体事件的风险说服了包工头拨款。工人拿到部分欠款离开，你从中截留了剩余的安抚金。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 150, "msg": "包工头识破了要挟，但依然甩出一笔钱让你处理。你私吞了资金，任由监工将工人打跑。"}
            ]
        }
    },
    {
        "id": "ev_h5_k2",
        "title": "走过场的安检",
        "desc": "上面突然派巡视组来查黑工和安全隐患。项目经理要求你把十几个没有资质且受了工伤的工人锁进地下室的水泵房，直到检查结束。",
        "options": [
            {
                "text": "偷偷买来消炎药和充足的食物，安抚他们在黑暗中熬过去",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -12, "hunger": 0, "money": -40, "msg": "你在暗中购买物资维持了他们的生存。这消耗了你不少精力和积蓄，地下室里没有发生因饥饿引发的冲突。"},
                    {"give_wound": None, "karma": 8, "energy": -30, "hunger": 0, "money": -90, "msg": "送药行为被项目部监控记录。你被处以违规罚款，并被要求写下保证书。"}
                ]
            },
            {
                "text": "严格执行命令落锁，但故意把通风口的铁栅栏撬松",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "你松开了部分栅栏。地下室保持了微弱的通风，巡视组没有察觉到异常。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 40, "msg": "项目部下发了封口费。你收下现金，无视了地下室传来的敲击声。"}
                ]
            },
            {
                "text": "死死锁住院门，并借机克扣他们这几天的伙食费据为己有",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 180, "msg": "你截留了项目部下发的隐蔽伙食费。检查结束后，你的账户里多出了一笔可观的数字。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 50, "msg": "你试图搜刮他们的随身财物，但只找到极少的零钱。工人们的反抗让你耗费了额外精力。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "捕捉到巡视组带队领导急于捞政绩的心理，匿名提供地下室线索",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 100, "msg": "巡视组循线查处了水泵房。项目部面临巨额罚款，你通过匿名渠道获取了举报奖金。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 160, "msg": "巡视组接受了项目部的公关。你拿到了一笔封口费，落锁的命令依然被强制执行。"}
            ]
        }
    },
    {
        "id": "ev_h5_p1",
        "title": "酝酿的罢工",
        "desc": "因为连续一个月的劣质发馊盒饭和无偿加班，木工组的带头人正在串联几个工头，准备明天集体停工闹事。一旦罢工，你的管理绩效将归零。",
        "options": [
            {
                "text": "连夜挨个找领头人谈判，承诺改善待遇并详细记录诉求",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -10, "hunger": 0, "money": -20, "msg": "你逐一记录诉求并稳住了领头人。罢工被平息，你的管理经验有所增加，但自费垫付了酒局开销。"},
                    {"give_wound": None, "prof": 20, "energy": -25, "hunger": 0, "money": -60, "msg": "谈判陷入僵局，你不得不自掏腰包垫付部分拖欠的伙食费。你平息了事态，但遭受了经济损失。"}
                ]
            },
            {
                "text": "利用工种之间的矛盾，分化瓦解他们的联盟",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "你利用工种间的利益差异分化了联盟。罢工计划流产，你掌握了分化底层的管理手段。"},
                    {"give_wound": None, "prof": -10, "energy": 15, "hunger": 0, "money": 0, "msg": "分化策略被识破。你以病假为由避开了随后的冲突爆发，在住处恢复了精力。"}
                ]
            },
            {
                "text": "直接通知外围的地痞混混，把带头挑事的人打进医院",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 150, "msg": "外部人员的介入迅速解散了聚集的工人。包工头对你的处理方式表示认可，并下发了奖金。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 40, "msg": "暴力冲突导致多人重伤。你被迫从奖金中拿出一大部分用于支付医疗赔偿和封口费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读透带头人只想自己捞好处的贪婪，用极低的成本单独收买他",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 130, "msg": "你用少量的现金直接收买了带头人。罢工被内部瓦解，你将项目部下发的维稳经费转入了个人账户。"},
                {"give_wound": None, "prof": 0, "energy": 25, "hunger": 0, "money": 0, "msg": "带头人收钱后继续煽动。你公开了转账记录引发工人们的内讧，你在旁观中耗费了大量时间。"}
            ]
        }
    },
    {
        "id": "ev_h5_p2",
        "title": "染血的考勤表",
        "desc": "上面要求你修改上个月的工伤报表和物料消耗清单。通过做假账，公司可以骗取高额的保险赔偿金，但出事的工人将一分钱也拿不到。",
        "options": [
            {
                "text": "通宵研究财务逻辑，做出完美且不留痕迹的假账",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -15, "hunger": -10, "money": -15, "msg": "你通过研究财务规则完成了无缝的账目修改。你掌握了虚报流程，但通宵作业严重消耗了体力。"},
                    {"give_wound": None, "prof": 20, "energy": -25, "hunger": 0, "money": -50, "msg": "账目核对出现多次逻辑错误。你被迫自费填补了部分数据亏空，在疲惫中完成了报表。"}
                ]
            },
            {
                "text": "套用以前的模板敷衍了事，反正没人会仔细查",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "粗略的模板修改通过了初审。你以极低的精力消耗完成了任务，并了解了审计的宽容度。"},
                    {"give_wound": None, "prof": -10, "energy": 0, "hunger": -20, "money": 0, "msg": "模板数据出现明显冲突被驳回。你饿着肚子重新录入数据，消耗了额外的时间。"}
                ]
            },
            {
                "text": "直接外包给后街的黑会计，自己从公司的拨款里吃巨额差价",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 170, "msg": "外部人员处理了复杂的平账逻辑。你从中截取了保险理赔的差价，完成了资金转移。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 30, "msg": "外部账目存在严重漏洞。你花费了大量资金疏通审计人员，最终收益被大幅削减。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "看穿大老板对税务审计的忌惮，制造一份阴阳账本将资金截流",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 140, "msg": "你利用税务审计的风险点制作了双轨账本。大老板被迫妥协，将一部分截留资金划入了你的账户。"},
                {"give_wound": None, "prof": 0, "energy": 0, "hunger": -30, "money": 0, "msg": "大老板派人没收了你的设备并给出警告。你在饥饿状态下被迫重新制作了标准假账，一无所获。"}
            ]
        }
    },
    {
        "id": "ev_h5_w1",
        "title": "食堂的暴动",
        "desc": "因为今天发下的盒饭里有一块长满绿毛的臭肉，压抑已久的工人们彻底爆发了。几百个人掀翻了桌子，有人已经抽出了脚手架上的钢管，局势随时失控。",
        "options": [
            {
                "text": "立刻退到安全门后，呼叫防暴保安并等待",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 35, "msg": "你退至安全区域。保安介入平息了骚乱，项目部向你发放了常规的应急通报补贴。"},
                    {"give_wound": "w_health_blunt", "energy": 0, "hunger": 0, "money": 15, "msg": "撤退途中，你被飞掷的杂物击中头部。你出现了眩晕症状，并花费了部分资金处理伤口。"}
                ]
            },
            {
                "text": "抓起大喇叭站到高处，用威压和承诺尝试分开领头人",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 80, "msg": "你的威慑与承诺暂时分化了人群。暴动中止，大老板对你的现场控制力表示认可并发放了奖金。"},
                    {"give_wound": "w_health_blunt", "energy": 0, "hunger": 0, "money": 0, "msg": "工人踹翻了桌子。你在倒地后遭到钝器击打，肋骨受损，不得不自行承担医疗后果。"}
                ]
            },
            {
                "text": "拎起一把消防斧直接跳进人群，以暴制暴强行镇压",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 180, "msg": "你使用暴力工具进行强行压制。现场在武力威胁下恢复秩序，你获得了高额的镇压酬金。"},
                    {"give_wound": "w_health_blunt", "energy": 0, "hunger": 0, "money": -20, "msg": "你被人群包围并遭到围殴。身体多处受到钝器创伤，老板事后以激化矛盾为由对你进行了罚款。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "感知到人群底层的恐惧，用他心通直呼领头人最软弱的牵挂",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 200, "msg": "你点出了领头人员的家庭软肋。对方放弃了对抗，高层根据现场录像对你的处理方式进行了高额奖励。"},
                {"give_wound": "w_health_blunt", "energy": 0, "hunger": 0, "money": 50, "msg": "领头人虽退缩，但其他工人对你进行了袭击。你头部受伤流血，在接受包扎后领取了部分奖金。"}
            ]
        }
    },
    {
        "id": "ev_h5_w2",
        "title": "摇摇欲坠的脚手架",
        "desc": "一场突如其来的暴雨狂风正在肆虐。三号楼劣质的脚手架根部已经出现了致命的弯折，如果不立刻派人去底部扣死安全锁，整面墙的架子都会倒塌。",
        "options": [
            {
                "text": "躲在雨棚里，通过对讲机逼迫底层工人上去修",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 40, "msg": "工人完成了底部的加固。你将抢修记录登记在自己名下，领取了项目部的抢险津贴。"},
                    {"give_wound": "w_health_ulcer", "energy": 0, "hunger": 0, "money": 10, "msg": "无人响应导致错失抢修时机。你在极度焦虑中诱发了胃溃疡发作，脚手架部分坍塌，你被扣除了当月绩效。"}
                ]
            },
            {
                "text": "披上雨衣走到危险区边缘，亲自指挥几个心腹抢险",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 90, "msg": "你带队进入了危险区域完成锁死。脚手架恢复稳定，老板根据抢险结果发放了奖金。"},
                    {"give_wound": "w_health_ulcer", "energy": 0, "hunger": 0, "money": 0, "msg": "极端的环境与高压指挥诱发了严重的应激性胃溃疡。你在现场发生呕吐，任务被迫中断。"}
                ]
            },
            {
                "text": "推开所有人，自己拎着大扳手冲进风雨中锁死致命节点",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 190, "msg": "你独自完成了节点的锁死。脚手架在坍塌边缘恢复结构强度，项目部为你下发了高额的特殊抢险金。"},
                    {"give_wound": "w_health_blunt", "energy": 0, "hunger": 0, "money": -30, "msg": "上方掉落的钢管击中了你的肩膀。你遭受严重的钝器钝挫伤，抢修失败，并被要求承担部分建材损失。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "看穿图纸设计的承重盲区，精准破坏次要结构以释放风阻",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 210, "msg": "你指导工人破坏了次要结构，风阻大幅降低。主架保全的同时省去了后续的拆除成本，你获得了全额奖金。"},
                {"give_wound": "w_health_ulcer", "energy": 0, "hunger": 0, "money": 40, "msg": "方案虽然成功，但高压的风险决策让你的胃部产生剧烈绞痛。你在身体极度不适中领取了基础奖金。"}
            ]
        }
    },
    {
        "id": "ev_h5_i1",
        "title": "不属于这里的花",
        "desc": "陪同大老板视察完工地后，你在他奢华的临时休息室里清理酒局残局。在真皮沙发的角落，你捡到了一个精美的丝绒盒，里面是一朵封存在晶莹琉璃中的永生花。在这个充斥着汗臭和血腥味的工地上，它显得极其突兀而珍贵。",
        "options": [
            {
                "text": "避开所有监控，把它悄悄塞进自己满是泥灰的外套内兜",
                "outcomes": [
                    {"give_item": "item_glazed_flower", "energy": -5, "hunger": 0, "money": -20, "msg": "为了避开监控与安保，你绕行了较远的路线。你消耗了体力并被扣除了脱岗费，但成功带出了丝绒盒。"},
                    {"give_item": "item_glazed_flower", "energy": -15, "hunger": 0, "money": -60, "msg": "保镖在出口处拦下了你。你支付了高额的封口费才得以脱身，物品最终留在了你的口袋里。"}
                ]
            },
            {
                "text": "拿着盒子追出去，试探着询问大老板是否遗落了东西",
                "outcomes": [
                    {"give_item": "item_glazed_flower", "energy": 0, "hunger": 0, "money": 0, "msg": "老板示意将其作为垃圾处理。你按照指令带走了盒子，合法获取了这件物品。"},
                    {"give_item": None, "energy": 0, "hunger": 0, "money": -30, "msg": "老板收回了盒子，并对你的行为表示怀疑。你遭到了严厉的训斥，并被扣除了一天的管理津贴。"}
                ]
            },
            {
                "text": "毫不留恋浪漫，直接联系城里的高档二手当铺变现",
                "outcomes": [
                    {"give_item": None, "energy": 0, "hunger": 0, "money": 140, "msg": "你联系了二手当铺。物品被顺利评估并回收，你获取了相应的现金收益。"},
                    {"give_item": None, "energy": -10, "hunger": 0, "money": -20, "msg": "当铺因物品来源拒绝高价回收。交易未果，物品随后被折返的助理收回，你损失了交通费用。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "感知到大老板对这朵花送礼对象的厌恶，主动提出帮他‘销毁’这段孽缘",
            "outcomes": [
                {"give_item": "item_glazed_flower", "energy": 0, "hunger": 0, "money": 120, "msg": "你点破了物品的处置难题。老板同意由你带走，并额外支付了一笔处理费用以确保封口。"},
                {"give_item": "item_glazed_flower", "energy": 0, "hunger": 0, "money": -40, "msg": "你以销毁的名义拿走了盒子。老板事后为了警告你保守秘密，以其他名义对你进行了经济处罚。"}
            ]
        }
    },
    {
        "id": "ev_h5_k3",
        "title": "烈日下的倒地者",
        "desc": "高温预警生效的第三天，一位上了年纪的临时工在浇筑混凝土时突然昏厥倒地，呼吸微弱。大包工头在电话里命令你，在叫救护车之前，必须先把人拖出工地红线外，避免被定性为安全生产事故。",
        "options": [
            {
                "text": "将他抬到工地外的绿化带旁，然后再拨打急救电话",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": -5, "hunger": 0, "money": 160, "msg": "你避开了所有的监控探头完成了转移。救护车拉走人后，财务把一笔事故处理费打到了你的私人账户上。"},
                    {"give_wound": None, "karma": -6, "energy": -15, "hunger": 0, "money": 50, "msg": "搬运过程耽误了抢救时间，人在半路上进了ICU。由于费用超标，上面分拨给你的处理费被大幅削减。"}
                ]
            },
            {
                "text": "没收他的出入证和劳保服，向医生宣称他是误入工地的闲散人员",
                "outcomes": [
                    {"give_wound": None, "karma": -10, "energy": -5, "hunger": 0, "money": 240, "msg": "你在急诊室的走廊上面不改色地做完了笔录。公司完美剥离了责任，你获得了超出预期的危机公关奖金。"},
                    {"give_wound": None, "karma": -10, "energy": -25, "hunger": 0, "money": 80, "msg": "家属第二天跑到大门外拉起了横幅。你耗费了整整一天的时间指挥保安堵门，分到手的钱缩水了一大半。"}
                ]
            },
            {
                "text": "连夜找黑中介伪造一份入职体检报告，证明他刻意隐瞒了重度心脏病",
                "outcomes": [
                    {"give_wound": None, "karma": -15, "energy": -5, "hunger": 0, "money": 350, "msg": "你把那份伪造的报告塞进了档案袋，将全部责任推给了躺在病床上的老人。上层对你的办事手段十分满意，下发了巨额奖赏。"},
                    {"give_wound": None, "karma": -15, "energy": -30, "hunger": 0, "money": 100, "msg": "伪造报告花费了不低的成本，你在打点关系时喝得烂醉如泥。最终拿回来的钱只剩下三成。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "看穿大包工头设有专门的事故兜底私账，以此要挟他走正规流程并索要封口费",
            "outcomes": [
                {"give_wound": None, "karma": 5, "energy": 0, "hunger": 0, "money": 280, "msg": "大包工头权衡利弊后选择了妥协。工人的医药费从私账里如数划拨，你也收到了一笔极其可观的封口费。"},
                {"give_wound": None, "karma": -6, "energy": -10, "hunger": 0, "money": 120, "msg": "大包工头被迫出了这笔钱，但随后就派人对你进行了一番恐吓。你收下了钱，也在工地里陷入了孤立。"}
            ]
        }
    },
    {
        "id": "ev_h5_k4",
        "title": "消失的尾款",
        "desc": "工程接近尾声，一笔用于结清外包劳工尾款的专款下发到了账上。财务主管在走廊里叫住你，暗示只要你能用手段把这群工人打发走，截留下来的钱就是你们内部的奖金。",
        "options": [
            {
                "text": "每天只发放三十元生活费，拖延时间让工人们自行离开",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": -5, "hunger": 0, "money": 150, "msg": "许多人耗不过高昂的城市物价，选择放弃尾款提桶回乡。你看着财务后台多出来的余额，将其提现到了自己的卡里。"},
                    {"give_wound": None, "karma": -6, "energy": -15, "hunger": 0, "money": 50, "msg": "几名年长的工人裹着破被子在你的办公室门外蹲守了三天。你被吵得无法工作，最终只截留下了极少的一部分。"}
                ]
            },
            {
                "text": "拿出一堆繁杂的物料损耗与违纪单，要求在尾款中强行扣除",
                "outcomes": [
                    {"give_wound": None, "karma": -10, "energy": -5, "hunger": 0, "money": 250, "msg": "你将厚厚的表格甩在桌上，工人们在看不懂的明细前按下了红手印。你分到了极高比例的扣款分成。"},
                    {"give_wound": None, "karma": -10, "energy": -25, "hunger": 0, "money": 80, "msg": "有人察觉到数据不对，围住了你的车。你不得不花钱雇佣外围的安保人员护送你离开，扣减了很大一部分利润。"}
                ]
            },
            {
                "text": "启用合同里的霸王条款，以工期延误为由宣称尾款全部清零",
                "outcomes": [
                    {"give_wound": None, "karma": -15, "energy": -5, "hunger": 0, "money": 350, "msg": "你在会议室里宣读了清零决定。财务主管对你干净利落的手段赞不绝口，将最大头的那笔专款打入了你的户头。"},
                    {"give_wound": None, "karma": -15, "energy": -30, "hunger": 0, "money": 90, "msg": "彻底的拒付引发了推搡与冲突。公司为了平息事态，强行拿走了这笔钱的大部分去打点关系，你只剩下了一点残羹冷炙。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读出财务主管正在挪用公款填补个人亏空，以此要挟他如数发薪并倒贴一笔钱",
            "outcomes": [
                {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 280, "msg": "财务主管面如死灰，不仅连夜结清了工人的账单，还四处借钱给你转了一笔巨款买平安。"},
                {"give_wound": None, "karma": -6, "energy": -15, "hunger": 0, "money": 130, "msg": "财务主管虽然被捏住把柄发了钱，但在账面上做了手脚，把你塑造成了共犯。你不得不用一部分封口费去洗清自己。"}
            ]
        }
    }
],
"intuition_1": [
    {
        "id": "ev_int1_k1",
        "title": "废料堆里的硬盘",
        "desc": "你在拆解一台报废的旧电脑时，发现了一块保存完好的机械硬盘。标签上用歪斜的笔迹写着“女儿的成长记录”。在这片垃圾场，数据贩子会花高价收购这种带有隐私数据的二手硬盘。",
        "options": [
            {
                "text": "自掏腰包购买防静电袋，按照主机箱上的快递单号寄回",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -5, "hunger": 0, "money": -15, "msg": "你花费了运费和包装费将硬盘寄出。几天后，你收到了一条简短的感谢短信，这让你在酸臭的垃圾站里感到一丝平静。"},
                    {"give_wound": None, "karma": 8, "energy": -15, "hunger": 0, "money": -35, "msg": "快递被退回，你不得不支付双倍运费。你在寒风中辗转找寻地址，消耗了大量精力，但最终亲手将它交给了那个憔悴的父亲。"}
                ]
            },
            {
                "text": "将其格式化清理干净，放在门卫室的失物招领处",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "你抹除了隐私以防止数据泄露，并把它留在了显眼的位置。你履行了底层人之间微弱的道德契约。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 20, "msg": "门卫大爷发现后直接把它转手卖给了黑市商人，并分了你20块钱。你看着手里的零钱，没有说话。"}
                ]
            },
            {
                "text": "直接将其扔给后街的数据黑商，换取一天的伙食费",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 70, "msg": "数据黑商对里面的隐私非常满意。你用这笔钱买了一份丰盛的晚餐，无视了那个家庭可能面临的勒索。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 15, "msg": "硬盘存在坏道，黑商只肯按废铁的价格回收。你做出了冷血的选择，却只换来几枚硬币。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读出黑商急需特定数据的焦虑，将硬盘加密后高价勒索他",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 60, "msg": "你看穿了黑商的底牌。你将硬盘用复杂算法加密后要挟他，不仅赚取了高额解密费，还在事后将原始数据悄悄发还给了原主人。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 50, "msg": "黑商被激怒，试图找人抢夺。你把硬盘砸碎作为威胁，最终只拿到了一笔妥协的封口费。数据毁了，你拿到了钱。"}
            ]
        }
    },
    {
        "id": "ev_int1_k2",
        "title": "失准的电子秤",
        "desc": "你排在队伍后方等待称重结算。前方的拾荒老人背着沉重的紫铜废料，但站长的电子秤显示出来的重量比实际少了将近四分之一。老人在寒风中恳求站长重新称量。",
        "options": [
            {
                "text": "走上前去，强行把自己的标准砝码放上电子秤进行校准",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -10, "hunger": 0, "money": -15, "msg": "你揭穿了站长的把戏，老人拿到了应得的钱。站长恼羞成怒，在你的结算单上扣除了部分‘磨损费’。"},
                    {"give_wound": None, "karma": 8, "energy": -25, "hunger": 0, "money": -40, "msg": "站长叫来几个打手将你推搡出去。你耗费了极大的体力才护住老人离开，自己一天的劳动成果被全盘没收。"}
                ]
            },
            {
                "text": "趁站长转身，偷偷把几块废铁塞进老人的编织袋里补足重量",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "你用底层的智慧完成了补偿。称重数字恢复了正常，老人拿到了钱，你回到了自己的工位。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 25, "msg": "站长发现了你的动作，他把你拉到一边，塞给你25块钱让你不要多管闲事。你收下了钱，老人的铜线被低价收走。"}
                ]
            },
            {
                "text": "在一旁附和站长的话，趁机要求提高自己这批货的单价",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 80, "msg": "你做了帮凶。站长很欣赏你的识时务，老人被赶走后，你的废料被给出了最高规格的单价。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 20, "msg": "站长对你的附和嗤之以鼻。老人的货被吞了，你的货同样被以最低价回收，你只分到了一点可怜的残羹。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "感知到站长害怕秤底遥控器被查的恐惧，直接索要高额封口费",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 65, "msg": "你精准地报出了遥控器的频段代码。站长面如死灰，不仅足额补发了老人的钱，还乖乖向你转了一笔账。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 55, "msg": "站长狗急跳墙想要销毁遥控器。你抢先一步拍照留存，他被迫支付了封口费，但老人的货已经被混入库房无法追回。"}
            ]
        }
    },
    {
        "id": "ev_int1_p1",
        "title": "腐蚀的电路板",
        "desc": "一辆满载着重度氧化电路板的黑车倾倒在分拣区。这些板子表面覆盖着刺鼻的化学包浆，需要在极短时间内凭直觉判断出哪些含有高纯度黄金触点，否则会被全部按废塑料处理。",
        "options": [
            {
                "text": "戴上双层手套，用强酸试剂一件件刮开包浆进行滴定测试",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -10, "hunger": 0, "money": -15, "msg": "你忍受着刺鼻的气体完成了精准筛选。你对微量贵金属的分布规律有了极深的理解，但自费购买了昂贵的试剂。"},
                    {"give_wound": None, "prof": 20, "energy": -25, "hunger": 0, "money": -35, "msg": "强酸挥发让你头晕目眩，衣服也被腐蚀出破洞。你筛选出了金板，但身体消耗严重，并扣除了服装费。"}
                ]
            },
            {
                "text": "依靠掂量重量和主板走线的光泽度进行盲分",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "你的直觉极其敏锐。通过微小的重量差，你成功分离出了高价值货物，熟练度大幅提升。"},
                    {"give_wound": None, "prof": -10, "energy": 12, "hunger": 0, "money": 0, "msg": "氧化的包浆干扰了你的判断，你把废板混了进去导致整批货被拒收。你在等待重新分拣时稍微恢复了些心力。"}
                ]
            },
            {
                "text": "把这堆难啃的骨头直接铲进粉碎机，去处理其他简单的货物",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 65, "msg": "你放弃了技术积累，选择了最高效的计件方式。处理简单废料让你在短时间内赚取了可观的基础提成。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 15, "msg": "站长发现了你挑肥拣瘦的行为，扣除了你当天的绩效系数。你白白错过了提升技能的机会。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读取黑车司机潜意识中的批次代号，直接挑出军工级原件",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 55, "msg": "你洞悉了这批货的源头！避开所有掩人耳目的废板，你精准提取出了军工级金封电容，获得了极高的收购价。"},
                {"give_wound": None, "prof": 0, "energy": 0, "hunger": -25, "money": 0, "msg": "信息提取受到干扰，你把大量精力耗费在破译暗号上。时间流逝，你饥肠辘辘，只能拿到基础工钱。"}
            ]
        }
    },
    {
        "id": "ev_int1_p2",
        "title": "废液池的沉淀物",
        "desc": "用于剥离金属的王水废液池达到了饱和，底部沉积着一层成分不明的重金属泥。按照规定必须由专业人员穿防护服清理，但站长要求你用简易捞网直接提取里面的铂金残留。",
        "options": [
            {
                "text": "严格按照安全手册，花钱租用防毒面具和长臂打捞器进行作业",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -8, "hunger": 0, "money": -20, "msg": "你安全地完成了提取，熟练掌握了复杂化学池的沉淀分布。虽然租用设备花费了你的钱，但你规避了致命风险。"},
                    {"give_wound": None, "prof": 20, "energy": -20, "hunger": 0, "money": -40, "msg": "沉重的装备让你举步维艰，你耗费了大量体力才捞出少许金属泥。扣除设备费后，你的收益成了负数。"}
                ]
            },
            {
                "text": "屏住呼吸，凭借手感在浓浊的废液中快速盲捞",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "你在极度危险中找到了捞取的黄金角度，手法越发熟练。网兜里沉甸甸的铂金泥让你获得了不错的评价。"},
                    {"give_wound": None, "prof": -10, "energy": 0, "hunger": -15, "money": 0, "msg": "酸气灼伤了你的呼吸道，你剧烈咳嗽着退出了废液池，什么也没捞到。饥饿感伴随着恶心涌了上来。"}
                ]
            },
            {
                "text": "敷衍地在表层刮两下，然后用普通泥土冒充沉淀物交差",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 75, "msg": "你成功用劣质泥浆糊弄了视察的收购商，不仅省了力气，还利用站长的疏忽私下卖掉了一点真实的边角料。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 20, "msg": "化验仪立刻报警。站长识破了你的把戏，骂骂咧咧地扣除了你的大部分工钱。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "看穿废液的化学分层规律，投入特定催化剂使其自动析出",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 65, "msg": "降维打击。你洞察了化学反应的捷径，纯净的金属块直接析出在池边。站长看呆了，当场支付了技术指导费。"},
                {"give_wound": None, "prof": 0, "energy": -20, "hunger": 0, "money": 0, "msg": "催化剂配比出现微小偏差，废液剧烈沸腾产生毒烟。你被迫撤离，消耗了大量精力应对随之而来的检查。"}
            ]
        }
    },
    {
        "id": "ev_int1_w1",
        "title": "膨胀的锂电池",
        "desc": "在拆解一批废旧手机时，一块严重鼓包的劣质锂电池突然发出嘶嘶声。外壳开始急剧膨胀，刺鼻的神经毒性气体正在泄露，随时可能发生剧烈爆炸。",
        "options": [
            {
                "text": "立刻屏住呼吸，用铁钳夹起它扔进远处的阻燃沙桶",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 25, "msg": "你熟练的应急处理避免了火灾，站长因此给你结算了基础的安全处置费。"},
                    {"give_wound": "w_intuition_neurotoxin", "energy": 0, "hunger": 0, "money": 10, "msg": "毒气在空气中迅速扩散。你虽然扔掉了电池，但吸入了微量重金属气体，剧烈的偏头痛瞬间袭来。"}
                ]
            },
            {
                "text": "在它爆炸前，用特制镊子飞速剥离下面那块值钱的钽电容",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 50, "msg": "你在火花溅出的前一秒抽出了贵重元件，并全身而退。你获得了这枚电容的高额回收价。"},
                    {"give_wound": "w_intuition_neurotoxin", "energy": 0, "hunger": 0, "money": 0, "msg": "电池在你面前裂开，高浓度的有毒溶剂雾化喷在你的面罩上。神经毒素渗透了防护，你的手指开始不受控制地抽搐。"}
                ]
            },
            {
                "text": "用湿透的防火毯死死捂住它，强行保全整块电池板的高价钴料！",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 90, "msg": "极其惊险的压制。你不仅保住了所有稀有金属，还扑灭了毒烟，站长爽快地支付了整板钴料的最高溢价。"},
                    {"give_wound": "w_intuition_neurotoxin", "energy": 0, "hunger": 0, "money": -15, "msg": "防火毯被烧穿，爆炸的冲击波混合着毒气将你掀翻。你不仅神经受损，还被扣除了一定数额的场地破坏费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读出供货商隐瞒危险品的恐慌，直接拍照留证并向其勒索索赔",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 95, "msg": "你看穿了这批货的违规底细。供货商害怕被举报，立刻通过转账息事宁人，你获得了一大笔精神损失费。"},
                {"give_wound": "w_intuition_neurotoxin", "energy": 0, "hunger": 0, "money": 15, "msg": "供货商拒绝赔付并挂断了电话。你在周旋时错过了处理电池的最佳时机，毒烟泄漏导致你神经受损，仅拿到了微薄的底薪。"}
            ]
        }
    },
    {
        "id": "ev_int1_w2",
        "title": "失控的超声波发射器",
        "desc": "你在翻找一批废弃医疗设备时，不小心触碰到了某个未完全断电的超声波清洗机主板。设备发出了突破人体承受极限的高频尖啸，同时伴随着刺眼的频闪强光。",
        "options": [
            {
                "text": "立刻戴上廉价隔音耳塞，闭眼摸索着寻找电源线",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 20, "msg": "你摸索着拔掉了插头，虽然耽误了干活，但在废料堆里找到了一些零钱。"},
                    {"give_wound": "w_intuition_migraine", "energy": 0, "hunger": 0, "money": 10, "msg": "廉价耳塞根本挡不住高频穿透，你的大脑仿佛被针扎般刺痛，感官过载让你只能拿到少许补偿。"}
                ]
            },
            {
                "text": "强忍着头晕目眩，直视频闪去分离主板上那颗昂贵的铂金探头",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 45, "msg": "你顶住了精神污染，成功切下了最值钱的核心部件。这笔钱足够让你吃上几天饱饭。"},
                    {"give_wound": "w_intuition_migraine", "energy": 0, "hunger": 0, "money": 0, "msg": "高频尖啸与强光的双重折磨彻底击溃了你的神经防线，强烈的搏动性偏头痛让你几乎无法站立。"}
                ]
            },
            {
                "text": "举起铁锤，冒着设备爆炸的风险直接砸碎发声单元！",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 85, "msg": "简单粗暴的物理破坏结束了折磨。你不仅清除了噪音，还从砸碎的单元里剥离出了大量高纯度银线去变卖。"},
                    {"give_wound": "w_intuition_migraine", "energy": 0, "hunger": 0, "money": -15, "msg": "碎片飞溅，高频电容在你耳边爆裂。致命的噪声峰值彻底损毁了你的听觉神经，不仅受伤还被要求赔偿工具损耗。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "感知到设备的声学共振频率，用另一块磁铁完美抵消磁场",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 90, "msg": "神乎其技的物理降噪！设备安静地停止了运转。你完整保留了昂贵的医疗部件并转手卖出，赚取了高昂的差价。"},
                {"give_wound": "w_intuition_migraine", "energy": 0, "hunger": 0, "money": 15, "msg": "磁场对消失败，设备发出了更加凄厉的尖啸。你的额叶皮层承受了超载放电，在一片眩晕中勉强拿到了保底工钱。"}
            ]
        }
    },
    {
        "id": "ev_int1_i1",
        "title": "未解锁的保险箱",
        "desc": "一台严重变形的重型保险箱被当做废铁卸在了分拣区。箱门紧锁，表面布满了暴力切割留下的焦痕。通过箱体缝隙，你能看到里面静静躺着一个封装着树脂吊坠的丝绒小盒。",
        "options": [
            {
                "text": "自费请站里的开锁老工匠小心翼翼地打开它",
                "outcomes": [
                    {"give_item": "item_amber_pendant", "energy": -5, "hunger": 0, "money": -20, "msg": "虽然支付了一笔不菲的开锁费，但箱门完好地打开了。你得到了这枚温润的虫珀吊坠。"},
                    {"give_item": "item_amber_pendant", "energy": -15, "hunger": 0, "money": -45, "msg": "老工匠手艺生疏，耗费了你大量时间去打下手。你扣除了高昂的工时费和开锁费，但死死护住了这个吊坠。"}
                ]
            },
            {
                "text": "依靠直觉和听诊器，尝试破解机械转盘的密码",
                "outcomes": [
                    {"give_item": "item_amber_pendant", "energy": 0, "hunger": 0, "money": 0, "msg": "咔哒一声，锁扣奇迹般地弹开。你没有花费一分钱，将这枚远离工业尘嚣的琥珀收入囊中。"},
                    {"give_item": None, "energy": -10, "hunger": 0, "money": -25, "msg": "复杂的防盗机制锁死了转盘。你不仅一无所获，还因为在非工作任务上耗费时间被站长扣除了绩效。"}
                ]
            },
            {
                "text": "无视里面的小玩意，直接把整个保险箱当特种废钢卖给炼钢厂",
                "outcomes": [
                    {"give_item": None, "energy": 0, "hunger": 0, "money": 75, "msg": "你做出了最符合经济理性的选择。保险箱的重量换取了厚厚一沓钞票，你在这个寒冷的城市里不需要多余的浪漫。"},
                    {"give_item": None, "energy": 0, "hunger": 0, "money": -20, "msg": "保险箱内部填充了大量不值钱的防火水泥。炼钢厂拒绝按特种钢收购，你倒贴了运输费，白忙一场。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读取丢弃者残留在密码锁上的潜意识，直接输入六位数字",
            "outcomes": [
                {"give_item": "item_amber_pendant", "energy": 0, "hunger": 0, "money": 55, "msg": "密码完全正确！你不仅拿到了那枚纯净的吊坠，还在箱底的夹层里发现了丢弃者遗忘的一卷现金。"},
                {"give_item": "item_amber_pendant", "energy": 0, "hunger": 0, "money": -25, "msg": "潜意识有些模糊，你试了几次才成功打开。站长看到了里面的东西，强行索要了一笔分成才允许你拿走吊坠。"}
            ]
        }
    }
],
"intuition_2": [
    {
        "id": "ev_int2_k1",
        "title": "抵押的学生机",
        "desc": "一个满脸惊恐的学生来到你的柜台，试图以极低的价格出售一台近乎全新的高端手机。你注意到手机壳里夹着一张别人的学生证，而几个放高利贷的地痞正在不远处盯着他。",
        "options": [
            {
                "text": "自掏腰包补足市场价的差额，并让他从市场的后门离开",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -10, "hunger": 0, "money": -20, "msg": "你用自己的钱填补了对方的窟窿。学生安全离开，你将手机匿名寄回了学生证上的地址。"},
                    {"give_wound": None, "karma": 8, "energy": -25, "hunger": 0, "money": -60, "msg": "地痞发现了你的小动作，在下班路上截住你强行索要了‘违约金’。你损失惨重，但保住了那个学生的底线。"}
                ]
            },
            {
                "text": "以不收来路不明的机器为由，面无表情地拒绝交易",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "你拒绝卷入这场麻烦，学生失落地走向了下一个柜台。你守住了底线。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 30, "msg": "隔壁的黑商收下了机器，事后分给你一笔转介绍的茶水费。你沉默地将钱收进了抽屉。"}
                ]
            },
            {
                "text": "利用他的恐惧疯狂压价，以废品的价格将手机收下",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 150, "msg": "你完成了极其冷血的资本积累。转手卖出后，你获得了数倍的利润。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 35, "msg": "手机绑定了隐藏的硬件锁，你无法破解，只能将其拆解卖废件，勉强赚回一点差价。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "感知到地痞对市场安保队长的畏惧，借用队长的名义强行驱离他们",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 80, "msg": "你精准的话术让地痞知难而退。学生感激涕零地留下了手机作为报答，你将机器转手，名利双收。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 130, "msg": "地痞虽然撤退，但学生也趁乱跑了。你在柜台上捡到了他们掉落的一个钱包，里面塞满了现金。"}
            ]
        }
    },
    {
        "id": "ev_int2_k2",
        "title": "医院的勒索硬盘",
        "desc": "你在收购一批报废企业电脑时，发现其中一块硬盘内保存着某医院被勒索软件锁死的核心解密密钥。黑市掮客开出了高额赏金要求销毁它，而医院的系统正处于瘫痪状态。",
        "options": [
            {
                "text": "花费时间连接跳板机，将密钥匿名发送给医院的技术科",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -12, "hunger": 0, "money": -15, "msg": "你耗费了大量精力抹除发送痕迹，甚至倒贴了网费。医院系统恢复了运转。"},
                    {"give_wound": None, "karma": 8, "energy": -30, "hunger": 0, "money": -50, "msg": "黑客追踪到了你的IP，用僵尸网络锁死了你用于交易的几部备用手机。你蒙受了极大的财产损失，但救了很多人。"}
                ]
            },
            {
                "text": "执行物理粉碎，将硬盘砸碎丢进垃圾桶以求自保",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "你彻底断绝了卷入风波的可能，平静地度过了这个下午。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 40, "msg": "你向掮客展示了粉碎后的残骸，他们支付了一笔辛苦费。你成为了黑产链条上的一环。"}
                ]
            },
            {
                "text": "联系暗网上的掮客，将硬盘高价出售给他们",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 160, "msg": "硬盘易手，大笔加密货币汇入你的账户。你无视了道德，选择了最现实的收益。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 40, "msg": "掮客利用信息差狠狠压了你的价，你只拿到了极少的一部分赏金。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "察觉到掮客对网警介入的极度恐慌，制造假报警记录进行双向敲诈",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 100, "msg": "你利用恐吓逼迫掮客支付了天价封口费，随后依然将密钥发给了医院。你完成了完美的黑吃黑。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 150, "msg": "掮客被逼急了直接中断交易。你截留了他们的定金，但硬盘在争执中彻底损坏。"}
            ]
        }
    },
    {
        "id": "ev_int2_p1",
        "title": "泡水的统货",
        "desc": "一个俗称‘水客’的走私者把一整箱高端手机倾倒在你的柜台上。机器的防水标全都变红了，但屏幕还能点亮。你有两分钟时间决定是否接盘，周围的其他同行已经开始围观。",
        "options": [
            {
                "text": "顶着同行的催促，拆开其中一台的后盖检查主板腐蚀程度",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -8, "hunger": 0, "money": -15, "msg": "你顶住了高压，确认了这批机器只是轻微受潮。你的验机手艺更加纯熟，但垫付了一些拆机损耗费。"},
                    {"give_wound": None, "prof": 20, "energy": -20, "hunger": 0, "money": -50, "msg": "由于动作太快，你扯断了一条昂贵的排线。你不得不自费赔偿这台机器，但积累了深刻的教训。"}
                ]
            },
            {
                "text": "凭借闻尾插接口的气味和掂量屏幕的手感进行盲估",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "依靠敏锐的嗅觉和触觉，你准确判断出这是伪造的水泡机，以极低价格收下，熟练度大幅上升。"},
                    {"give_wound": None, "prof": -10, "energy": 12, "hunger": 0, "money": 0, "msg": "你判断失误，放弃了这批货。为了平复懊恼的情绪，你退到一旁抽了根烟，恢复了部分精力。"}
                ]
            },
            {
                "text": "直接盲收下这批货，然后加价五十块立刻打包转给旁边的新手",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 130, "msg": "你在两分钟内完成了一次风险转移，空手套白狼赚取了可观的差价。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 30, "msg": "新手看出了端倪拒绝接盘。你只能将其作为报废主板处理，勉强收回成本。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读出水客脑海中关于这批货是在淡水还是海水中浸泡的记忆",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 110, "msg": "明确是纯净水受潮！你以废品价包圆了这批货，简单烘干后便恢复如初，获得了极高的利润和经验。"},
                {"give_wound": None, "prof": 0, "energy": 25, "hunger": 0, "money": 0, "msg": "读取过程中被其他嘈杂的思绪干扰，你错过了交易时机。你借此机会闭目养神，恢复了大量心力。"}
            ]
        }
    },
    {
        "id": "ev_int2_p2",
        "title": "高仿的摄像头模组",
        "desc": "供应商送来了一盘声称是原厂拆机的手机摄像头模组。市场里充斥着通过修改固件伪装的高仿件，只有剥离最外层的镜片镀膜才能辨别真伪。",
        "options": [
            {
                "text": "使用专业的化学溶剂，现场对随机抽取的样品进行镀膜腐蚀测试",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -10, "hunger": 0, "money": -20, "msg": "你严谨的测试确认了模组的真伪。你对元器件的辨识力达到了新高度，但毁坏了几个样品并支付了溶剂费用。"},
                    {"give_wound": None, "prof": 20, "energy": -25, "hunger": 0, "money": -45, "msg": "刺鼻的溶剂挥发让你眼睛流泪不止，操作失误导致一整排模组报废。你学到了教训，但承受了经济损失。"}
                ]
            },
            {
                "text": "在强光灯下，通过观察排线针脚的打胶工艺进行外观鉴别",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "凭借过硬的眼力，你找出了高仿件的破绽，成功避免了损失，鉴定经验随之增加。"},
                    {"give_wound": None, "prof": -10, "energy": 0, "hunger": -20, "money": 0, "msg": "长时间盯着强光让你视觉疲劳，最终判断失误收下了假货。你因为极度专注而感到强烈的饥饿。"}
                ]
            },
            {
                "text": "以极低的价格整体打包，准备混在真货里卖给散客",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 140, "msg": "你放弃了专业底线，选择了利润最大化。这批混发货物为你带来了极高的短期收益。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 40, "msg": "散客当场验机发现了问题，大闹柜台。你为了平息事端不得不进行退赔，收益大幅缩水。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "听到供应商心里默念的代工厂批次号缺陷，直接点出造假源头",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 120, "msg": "精准的降维打击！供应商吓得以为遇到了行业查假大佬，乖乖留下一批真货作为封口费离开。"},
                {"give_wound": None, "prof": 0, "energy": 30, "hunger": 0, "money": 0, "msg": "供应商恼羞成怒收起货直接走了。你懒得争执，靠在椅子上闭目休息，恢复了大量精力。"}
            ]
        }
    },
    {
        "id": "ev_int2_w1",
        "title": "狂躁的退货客",
        "desc": "一个壮汉怒气冲冲地砸向你的柜台，手里攥着昨天从你这里买走的二手手机。电池严重鼓包撑裂了后盖，他大声咆哮着要求你赔偿三倍的机器款。",
        "options": [
            {
                "text": "忍气吞声，迅速从收银盒里掏出原价退还给他以求息事宁人",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 25, "msg": "你用极快的退款速度平息了争端，避免了柜台被砸。收回的机器还能拆解出部分零件变现。"},
                    {"give_wound": "w_intuition_insomnia", "energy": 0, "hunger": 0, "money": -10, "msg": "壮汉拿了退款依然不依不饶地辱骂了你十分钟。长期的压抑引发了严重的神经衰弱，你损失了金钱和睡眠。"}
                ]
            },
            {
                "text": "指着墙上‘离柜概不负责’的告示，冷冷地拒绝他的无理要求",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 70, "msg": "你的强硬态度让他知难而退，他骂骂咧咧地走了。你不仅保住了利润，还顺手卖给围观者几个配件。"},
                    {"give_wound": "w_intuition_insomnia", "energy": 0, "hunger": 0, "money": 0, "msg": "壮汉一拳砸碎了你的玻璃展示柜。玻璃爆裂的巨响诱发了你的应激反应，神经衰弱进一步加剧。"}
                ]
            },
            {
                "text": "指出充电口有非原装快充的高温烧蚀痕迹，要求他赔偿你的名誉损失",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 150, "msg": "你极其专业的反向施压让对方哑口无言。为了掩盖自己使用劣质充电器的事实，他反而赔了你一笔钱了事。"},
                    {"give_wound": "w_intuition_insomnia", "energy": 0, "hunger": 0, "money": -20, "msg": "他恼羞成怒，抓起鼓包的手机重重砸在你的额头上。剧烈的冲击导致你彻夜难眠，并扣除了医药费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读取他的短期记忆，发现手机是他昨晚掉进火锅里导致短路的",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 130, "msg": "你平静地报出了那家火锅店的名字和桌号。壮汉满脸见鬼的表情，扔下机器落荒而逃，你将其修复后再次售出。"},
                {"give_wound": "w_intuition_insomnia", "energy": 0, "hunger": 0, "money": 20, "msg": "他因为谎言被戳穿而极度暴躁，推倒了你的货架。你勉强收拢了残局，但极度的紧张让你陷入长期的失眠。"}
            ]
        }
    },
    {
        "id": "ev_int2_w2",
        "title": "突击的市场清查",
        "desc": "便衣市场监管人员突然封锁了电子城的出口，开始逐个柜台核查是否存在无标的高仿配件。你的抽屉里正存放着一批没有任何合格证的屏幕总成。",
        "options": [
            {
                "text": "立刻将屏幕扫进黑色垃圾袋，顺着柜台底部的废料槽丢弃",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 25, "msg": "你果断的抛弃行为让你避开了检查。通过变卖剩余的正规配件，你勉强维持了正向收益。"},
                    {"give_wound": "w_intuition_paranoia", "energy": 0, "hunger": 0, "money": -10, "msg": "你处理得太慢，检查人员在废料槽前盘问了你许久。极度的紧张感催生了严重的迫害妄想，你损失了货款。"}
                ]
            },
            {
                "text": "在检查人员靠近前，迅速将高仿抽屉与正品模型抽屉对调",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 80, "msg": "你的手法快如闪电。检查人员核对了正品模型后离开，你的生意得以继续，利润丝毫无损。"},
                    {"give_wound": "w_intuition_paranoia", "energy": 0, "hunger": 0, "money": 0, "msg": "检查人员似乎察觉到了什么，在你的柜台前停留了整整半个小时。这种悬在头顶的铡刀感让你陷入了严重的妄想症。"}
                ]
            },
            {
                "text": "迎上前去，在递交的营业执照下夹带一卷钞票进行试探",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 160, "msg": "极其精准的潜规则运作。对方不动声色地收下并跳过了你的区域，你利用这段真空期大肆出货。"},
                    {"give_wound": "w_intuition_paranoia", "energy": 0, "hunger": 0, "money": -30, "msg": "检查人员厉声拒绝了贿赂，并对你进行了最严厉的登记审查。虽然最终没查出实物，但你陷入了被长期监视的极度恐慌中。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "听到带队人心里正为某款老机器缺乏维修件而发愁，主动献上备件",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 150, "msg": "你投其所好的举动化解了危机。对方不仅不再查你，还按照市场价的两倍支付了备件费用，你安然度过清查。"},
                {"give_wound": "w_intuition_paranoia", "energy": 0, "hunger": 0, "money": 30, "msg": "对方收下了备件但也严肃地警告了你。这种处于灰色地带的拉扯让你的精神极其紧绷，诱发了被迫害妄想。"}
            ]
        }
    },
    {
        "id": "ev_int2_i1",
        "title": "走私盒里的银光",
        "desc": "你在验一批通过灰色渠道进来的高端耳机统货。在拆解其中一个明显超重的包装盒时，底部的绒布夹层里滑落出一个尚未拆封的丝绒小袋，里面装着一枚做工极其精密的纯银音乐吊坠。",
        "options": [
            {
                "text": "借着清点废纸盒的动作，将它连同丝绒袋一起扫进自己的围裙口袋",
                "outcomes": [
                    {"give_item": "item_silver_pendant", "energy": -5, "hunger": 0, "money": -15, "msg": "你小心地完成了转移。虽然因为动作放缓被扣除了几件的计件费，但你保住了这枚干净的吊坠。"},
                    {"give_item": "item_silver_pendant", "energy": -15, "hunger": 0, "money": -45, "msg": "你的动作引起了档口老板的怀疑。你被迫交了一笔罚款才把事情平息，但依然死死将吊坠攥在手心。"}
                ]
            },
            {
                "text": "趁着档口老板转身接电话，以最快的手速将其直接塞进袖管",
                "outcomes": [
                    {"give_item": "item_silver_pendant", "energy": 0, "hunger": 0, "money": 0, "msg": "你的手速快如闪电，在无人察觉的瞬间完成了藏匿。你没有付出任何资源代价就拿到了它。"},
                    {"give_item": None, "energy": -10, "hunger": 0, "money": -20, "msg": "老板刚好回头挂断了电话。你只能将其假装成废件推开，还因为心虚打翻了一盒螺丝，赔了一点折损费。"}
                ]
            },
            {
                "text": "拍下照片发给隔壁做奢侈品回收的同行，就地变现",
                "outcomes": [
                    {"give_item": None, "energy": 0, "hunger": 0, "money": 140, "msg": "同行迅速转来了收购款。你将这件昂贵的首饰换成了厚厚一沓钞票，继续投入到麻木的分拣中。"},
                    {"give_item": None, "energy": 0, "hunger": 0, "money": -20, "msg": "同行看出了这是走私夹带的脏物，恶意压价不成反向老板告发。你被迫交出吊坠，还被扣了一天的伙食补贴。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "感知到这批货的走私客正急于脱手脱身，故意大声报出包装盒的重量异常",
            "outcomes": [
                {"give_item": "item_silver_pendant", "energy": 0, "hunger": 0, "money": 55, "msg": "走私客害怕引来市场保安的注意，迅速塞给你一笔封口费，并把那个小袋子推给了你。你安静地收下了两者。"},
                {"give_item": "item_silver_pendant", "energy": 0, "hunger": 0, "money": -25, "msg": "走私客虽然把东西扔给了你以求脱身，但在争执中推倒了你的工具箱。你自费清理了残局，但拿到了吊坠。"}
            ]
        }
    }
],
"intuition_3": [
    {
        "id": "ev_int3_k1",
        "title": "水泡的诊断单",
        "desc": "一对中年夫妇带着一辆普通的家用轿车来做评估，他们急需这笔钱支付住院费。老板在内线频道里要求你使用修改过参数的OBD检测仪，伪造发动机涉水故障，以此将收购价压低七成。",
        "options": [
            {
                "text": "关掉检测仪，向夫妇低声指出附近另一家正规车行的位置",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -10, "hunger": 0, "money": -30, "msg": "他们带着疑惑离开，最终以正常价格卖掉了车。老板查监控发现了你的举动，扣除了你当天的底薪。"},
                    {"give_wound": None, "karma": 8, "energy": -20, "hunger": 0, "money": -70, "msg": "老板的眼线立刻截住了他们，并当场拆穿了你。你被停岗检查，缴纳了高额的营业损失罚款。"}
                ]
            },
            {
                "text": "以设备故障为由拖延评估进度，迫使他们自行离开",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "你在车底磨蹭了半个小时，夫妇等不及便开车前往了下一家市场。你避开了直接的冲突。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 25, "msg": "老板看穿了你的消极怠工，亲自出面完成了欺诈收购。事后他将一小部分差价扔在了你的办公桌上。"}
                ]
            },
            {
                "text": "插上修改过的检测仪，向他们出示满屏红色的虚假故障码",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 170, "msg": "你在绝望的家属面前完成了完美的压价。这辆车被低价收进车行，你分得了极高的灰色提成。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 45, "msg": "家属虽然接受了价格，但老板以检测费用的名义扣除了你原本的提成比例，你只拿到了微薄的跑腿费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读取老板的资金流水记忆，发现这辆车是某个大客户急需的现货",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 110, "msg": "你利用信息差直接联系了那位大客户，逼迫老板以市场价收车。夫妇拿到了救命钱，大客户支付了你一笔丰厚的中介费。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 140, "msg": "老板被要挟后直接越过你完成了交易。为了封口，他强行给你转了一笔账，夫妇依然被狠狠压了价。"}
            ]
        }
    },
    {
        "id": "ev_int3_k2",
        "title": "事故车的暗格",
        "desc": "在拆解一辆发生过重大致死事故的跑车座椅时，你发现夹层里缝着一个装满现金的牛皮纸袋。拖车司机站在车间门口抽烟，他的视线时不时扫向你这边。",
        "options": [
            {
                "text": "将纸袋留在原地，打电话通知交警队前来提取遗物",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -12, "hunger": 0, "money": -15, "msg": "警方取走了现金，死者的家属得到了这笔遗产。你因为耽误了拆解进度被扣除了部分工时费。"},
                    {"give_wound": None, "karma": 8, "energy": -25, "hunger": 0, "money": -50, "msg": "拖车司机发现你报了警，在警方赶来前与你发生了激烈的推搡。你受了轻伤，现金被警方带走，你付了医药费。"}
                ]
            },
            {
                "text": "将纸袋塞进工具箱底层，准备下班后匿名寄给车主家属",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "你躲过了拖车司机的视线，完成了暗中的转移。你在下班路上的快递站寄出了这笔钱。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 35, "msg": "拖车司机在出车间时拦住了你，强行拿走了大部分现金，只留给你几张钞票作为封口费。"}
                ]
            },
            {
                "text": "把纸袋拿出来，当着拖车司机的面将其一分为二",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 160, "msg": "你们在沉默中完成了分赃。这笔带有血迹的现金极大地缓解了你目前的生存压力。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 40, "msg": "司机嫌你分得太多，仗着体型优势夺走了大半部分，你只抢到了剩下的几张零钞。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "感知到司机隐瞒了车祸起因的心理波动，录音要挟其交出所有财物",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 80, "msg": "司机害怕肇事逃逸的真相曝光，不仅放弃了现金，还倒贴了一笔封口费。你将原款上交，独吞了封口费。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 130, "msg": "司机被逼急了直接翻脸离开。你拿到了全部现金，但为了避免报复，只能将其据为己有并购买防身器械。"}
            ]
        }
    },
    {
        "id": "ev_int3_p1",
        "title": "精密的切割车",
        "desc": "一辆证件齐全的高端进口车停在评估区。外观漆面完美无瑕，但底盘重量数据有极微小的偏差。你需要判断这是否是一辆由两台事故车前后拼接而成的切割车。",
        "options": [
            {
                "text": "钻入车底，使用酸性脱漆剂一点点剥离B柱下方的防锈涂层",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -12, "hunger": 0, "money": -25, "msg": "你在酸性气味中确认了内部极其隐蔽的焊缝。你积累了深厚的底盘鉴定经验，但支付了化学试剂的费用。"},
                    {"give_wound": None, "prof": 20, "energy": -30, "hunger": 0, "money": -60, "msg": "狭小的空间导致试剂滴落，腐蚀了你的外套并灼伤了皮肤。你成功找出了拼接痕迹，但付出了高昂的代价。"}
                ]
            },
            {
                "text": "利用工业内窥镜，通过排水孔检查门槛内部的防腐蜡状态",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "内窥镜传回了内部生锈的真实画面，你准确出具了拒收报告，大幅提升了对隐蔽结构的直觉。"},
                    {"give_wound": None, "prof": -10, "energy": 12, "hunger": 0, "money": 0, "msg": "内窥镜探头卡在了复杂的管道内部无法取出。你在维修设备时消耗了大量时间，只得在一旁休息。"}
                ]
            },
            {
                "text": "无视疑点，仅凭发动机工况良好就直接签发通过评估的单据",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 140, "msg": "极速的流转让你赚取了高额的效率奖金。这辆定时炸弹被成功倒卖给了不知情的下家。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 30, "msg": "最终买家在保养时发现了底盘问题并回来闹事。老板扣除了你当月的责任准备金，你仅拿到保底工资。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读取卖车人视线中对后备箱备胎槽的刻意回避，直接拆除该区域隔音棉",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 90, "msg": "你一针见血地撕开了拼接处的伪装胶条。卖车人震惊于你的专业度，老板也对你极度赞赏并下发了奖金。"},
                {"give_wound": None, "prof": 0, "energy": 25, "hunger": 0, "money": 0, "msg": "你强行拆除隔音棉时扯断了后备箱的线束。虽然证实了猜想，但赔偿抵消了奖金，你在车厢内坐着平复了心跳。"}
            ]
        }
    },
    {
        "id": "ev_int3_p2",
        "title": "锁死的混动系统",
        "desc": "一辆混合动力车的电池管理系统处于死锁状态。原厂的诊断软件需要授权密码，你面前只有一块万用表，如果不手动测试电芯电压，就无法给出这套系统的真实估值。",
        "options": [
            {
                "text": "拆开高压防护罩，逐个节点手动测试几百个电芯的实时电压",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -15, "hunger": -10, "money": -15, "msg": "长达数小时的高危操作让你摸清了电池包的衰减规律。极度的专注让你消耗了大量心力与体力。"},
                    {"give_wound": None, "prof": 20, "energy": -30, "hunger": 0, "money": -70, "msg": "表笔滑动导致了微小的电弧短路。你击穿了其中一个模块，自费赔偿了损失，但在故障排查上有了深刻的记忆。"}
                ]
            },
            {
                "text": "启动发动机，通过聆听冷却风扇的运转频率来评估热失控状况",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "你依靠经验得出了相对准确的衰减曲线，这套基于直觉的评估体系让你在行业内的技术愈发成熟。"},
                    {"give_wound": None, "prof": -10, "energy": 0, "hunger": -20, "money": 0, "msg": "复杂的环境噪音干扰了你的判断，你给出了错误的估值报告，重新返工让你错过了饭点。"}
                ]
            },
            {
                "text": "插上破解版的OBD转接头，强制清除故障码然后按正常车况出单",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 150, "msg": "系统的警告灯熄灭了十分钟，这十分钟足够你完成交易并拿到丰厚的估值抽成。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 20, "msg": "劣质的破解设备引发了车载电脑的主板烧毁。评估不仅终止，你还被停发了大部分劳务费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "提取前车主残留在中控台上的焦虑记忆，直接锁定第二排下方的故障模块",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 85, "msg": "你直接拆开了病灶所在的面板。精准的定位节省了所有的排查时间，老板对你的效率极度满意并追加了提成。"},
                {"give_wound": None, "prof": 0, "energy": -20, "hunger": 0, "money": 45, "msg": "定位虽然准确，但模块内部的酸液泄漏导致你花费了极大的精力去清理污染，最终只拿到了保底的工时费。"}
            ]
        }
    },
    {
        "id": "ev_int3_w1",
        "title": "封闭的后备箱",
        "desc": "一辆被长期遗弃在荒地的抵押车被拖了回来。车辆的后备箱锁芯完全锈死，四周的缝隙被防水胶死死封住，隐约有刺鼻的化学合成物气味渗出。",
        "options": [
            {
                "text": "站在一米开外，使用长柄撬棍强行破坏锁扣结构",
                "outcomes": [
                    {"give_wound": None, "energy": -10, "hunger": 0, "money": 30, "msg": "后备箱弹开，内部只是一堆腐烂的化肥。你规避了风险，拿到了标准的开箱费。"},
                    {"give_wound": "w_intuition_anxiety", "energy": 0, "hunger": 0, "money": 15, "msg": "撬开的瞬间，强烈的未知恐惧让你的心脏疯狂跳动。里面虽空无一物，但这种对未知的极度防备感加重了你的心理创伤。"}
                ]
            },
            {
                "text": "启动角磨机，近距离切割连接处的金属铰链",
                "outcomes": [
                    {"give_wound": None, "energy": -15, "hunger": 0, "money": 75, "msg": "你切开了铰链，发现了一批未损坏的汽车配件。你将配件单独登记造册，获取了额外的提成。"},
                    {"give_wound": "w_intuition_vestibular", "energy": 0, "hunger": 0, "money": -10, "msg": "切割产生的高温点燃了内部泄露的溶剂。你吸入了大量的有毒烟雾，强烈的眩晕感让你倒在地上，并损失了医药费。"}
                ]
            },
            {
                "text": "从被砸碎的后座通道爬进去，在黑暗封闭的空间内手动解锁拉线",
                "outcomes": [
                    {"give_wound": None, "energy": -20, "hunger": 0, "money": 170, "msg": "你在漆黑的后备箱内摸到了开关。里面藏着一批高价值的电子元件，老板对你的大胆赞赏有加，支付了高额奖金。"},
                    {"give_wound": "w_intuition_anxiety", "energy": -10, "hunger": 0, "money": -30, "msg": "狭小黑暗的空间与刺鼻的气味诱发了极端的幽闭恐惧症。你在里面剧烈挣扎，不仅破坏了内饰被扣钱，心理也留下了阴影。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读出拖车司机试图隐瞒的底盘夹层位置，直接绕过后备箱按下隐藏开关",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": -5, "hunger": 0, "money": 150, "msg": "机关弹开，你不仅安全开启了后备箱，还查获了拖车司机私藏的违禁品，获得了老板发放的内部举报奖金。"},
                {"give_wound": "w_intuition_vestibular", "energy": 0, "hunger": 0, "money": 20, "msg": "隐藏开关连着防盗警报。刺耳的警报器近距离炸响，高频声波重创了你的内耳前庭系统，只拿到了微薄的基础工时费。"}
            ]
        }
    },
    {
        "id": "ev_int3_w2",
        "title": "失控的下坡路",
        "desc": "你在试驾一辆经过重度改装的性能车，以评估其变速箱状态。当车辆以高转速进入盘山公路的连续下坡弯道时，制动踏板突然失去了所有的阻力。",
        "options": [
            {
                "text": "立刻拉起机械手刹，在直道上强行抱死后轮使车辆停下",
                "outcomes": [
                    {"give_wound": None, "energy": -10, "hunger": 0, "money": 40, "msg": "轮胎在柏油路面上拖出长长的黑印。你成功逼停了车辆，赚取了故障排查的基础费用。"},
                    {"give_wound": "w_intuition_vestibular", "energy": 0, "hunger": 0, "money": 10, "msg": "强烈的急刹减速导致你头部猛烈撞击在头枕上。剧烈的震荡引发了阵发性眩晕，你勉强拿到了部分工时费。"}
                ]
            },
            {
                "text": "迅速连降三挡利用发动机制动，同时操控方向盘切入路侧的碎石带减速",
                "outcomes": [
                    {"give_wound": None, "energy": -15, "hunger": 0, "money": 85, "msg": "教科书般的应急操作。你不仅保全了车辆外观，还测试出了变速箱的极限性能，获得了高昂的技术提成。"},
                    {"give_wound": "w_intuition_anxiety", "energy": 0, "hunger": 0, "money": -15, "msg": "碎石带的颠簸让车辆差点失控滑下悬崖。这种与死亡擦肩而过的极度恐惧，让你的神经系统陷入了长期的紧绷。"}
                ]
            },
            {
                "text": "不减速直接挂入低挡位，利用弯道的护栏进行摩擦漂移过弯以测试底盘刚性",
                "outcomes": [
                    {"give_wound": None, "energy": -25, "hunger": 0, "money": 190, "msg": "极度疯狂的试驾。你完美掌控了车辆的动态极限，写出了最具价值的改装评估报告，买家支付了天价的咨询费。"},
                    {"give_wound": "w_intuition_vestibular", "energy": -15, "hunger": 0, "money": -50, "msg": "车辆重重撞在护栏上发生了旋转。连续的翻滚彻底摧毁了你的空间定位能力，不仅受了重伤，还被要求赔偿部分车损。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读取改装厂技师残留的恶念，提前两百米切断了被做了手脚的刹车助力泵油路",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": -5, "hunger": 0, "money": 160, "msg": "你识破了针对买家的暗杀陷阱。买家得知真相后大为震惊，支付了巨额的封口费和感谢金。"},
                {"give_wound": "w_intuition_anxiety", "energy": 0, "hunger": 0, "money": 15, "msg": "虽然提前减速避免了车祸，但这种直面他人赤裸恶意的读取，让你的迫害妄想症状进一步加深，勉强收下了一点报酬。"}
            ]
        }
    },
    {
        "id": "ev_int3_i1",
        "title": "空调深处的盒子",
        "desc": "这辆因为破产被查封的豪华轿车内部被拆得七零八落，讨债公司已经搜刮走了所有值钱的表面物件。但在评估空调压缩机时，你注意到副驾驶深处的通风管内卡着一个小巧的丝绒盒。",
        "options": [
            {
                "text": "拆卸大半个中控台，将内部的管道完全分离以取出物品",
                "outcomes": [
                    {"give_item": "item_opal_brooch", "energy": -15, "hunger": 0, "money": -20, "msg": "你花费了大量时间复原内饰，虽然扣除了部分工时，但你得到了这枚光彩流转的欧泊石胸针。"},
                    {"give_item": "item_opal_brooch", "energy": -30, "hunger": 0, "money": -55, "msg": "复杂的卡扣导致部分塑料件断裂。你自费赔偿了内饰损耗，并在极度疲惫中将盒子塞进了自己的口袋。"}
                ]
            },
            {
                "text": "使用细长的柔性铁丝，顺着格栅缝隙一点点将其钓出",
                "outcomes": [
                    {"give_item": "item_opal_brooch", "energy": 0, "hunger": 0, "money": 0, "msg": "你的耐心得到了回报。盒子完好地落入手中，你没有惊动任何人，获得了这件干净的礼物。"},
                    {"give_item": None, "energy": -10, "hunger": 0, "money": -25, "msg": "铁丝不慎拨动了通风翻板，盒子顺着管道彻底掉入了不可触及的深处。你白白浪费了精力。"}
                ]
            },
            {
                "text": "无视这个无法确定的杂物，快速完成车辆的整体估值报告",
                "outcomes": [
                    {"give_item": None, "energy": 0, "hunger": 0, "money": 140, "msg": "你以最高效的速度提交了报告。老板对你的产出非常满意，发放了全额的评估提成。"},
                    {"give_item": None, "energy": 0, "hunger": 0, "money": -30, "msg": "后续清理人员发现了盒子并上交。老板认为你评估不仔细，扣除了一部分的提成作为惩罚。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读取前车主藏匿时的记忆，按下手套箱后方隐蔽的工程维护开关",
            "outcomes": [
                {"give_item": "item_opal_brooch", "energy": 0, "hunger": 0, "money": 120, "msg": "整个面板应声落下。你不仅轻松拿到了这枚欧泊石胸针，还在同一夹层里找到了车主遗留的一叠应急现金。"},
                {"give_item": "item_opal_brooch", "energy": -5, "hunger": 0, "money": -15, "msg": "开关因长时间未使用而生锈发卡。你用力过猛扭伤了手腕，支付了一点医药费，但最终拿到了这件礼物。"}
            ]
        }
    }
],
"intuition_4": [
    {
        "id": "ev_int4_k1",
        "title": "被扣押的靶向药",
        "desc": "一批缺乏进口批文的抗癌仿制药被混在清仓尾货里。虽然没有正规标签，但这些药是许多底层患者维持生命的唯一途径。几个黄牛正站在你的仓库外，准备以高出原价三倍的价格买断这批货。",
        "options": [
            {
                "text": "拒绝黄牛，按照底册上的患者联系方式原价分发邮寄",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -12, "hunger": 0, "money": -30, "msg": "你花费了大量精力核对地址并承担了邮费。患者们拿到了药，你看着空荡荡的仓库，清点着亏损的账目。"},
                    {"give_wound": None, "karma": 8, "energy": -30, "hunger": 0, "money": -80, "msg": "黄牛发现你断了他们的财路，在暗中破坏了你的发货渠道。你不得不自掏腰包赔偿运费，并耗费整晚时间重新打包。"}
                ]
            },
            {
                "text": "以不碰高风险违禁品为由，原封不动地将货退回给走私客",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "你选择了明哲保身，没有赚这笔钱，也没有成为压榨病患的帮凶。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 30, "msg": "走私客收回了货物，为了封口分给了你一点茶水费。你很清楚这批药最终还是会流入黄牛手中。"}
                ]
            },
            {
                "text": "将整批货直接交给报价最高的黄牛，不再过问去向",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 170, "msg": "货物清仓，一大笔资金转入了你的匿名账户。你完成了极其现实的资本积累。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 40, "msg": "黄牛在交接时以药盒破损为由强行压价。你急于脱手，只赚取了极少量的差价。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读取黄牛的手机密码，直接联系并把货卖给他们上线的代理商",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 110, "msg": "你利用信息差越过了中间商，迫使上线以平价收购并承诺直供患者。上线为了堵住你的嘴，额外支付了一笔中介费。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 140, "msg": "上线代理商被激怒，虽然买下了货，但动用关系冻结了你的部分账户。你利用多重跳板洗出了部分资金，完成了交易。"}
            ]
        }
    },
    {
        "id": "ev_int4_k2",
        "title": "破产厂长的私账",
        "desc": "收购一家倒闭服装厂的库存时，你在打包的货堆里发现了一本隐藏的私账，里面记录了厂长卷款跑路前藏匿的资产位置。此时门外正围堵着几十个讨要工资的绝望工人。",
        "options": [
            {
                "text": "整理账目线索，匿名将其寄给门外的工人代表",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -10, "hunger": 0, "money": -15, "msg": "你躲在暗处完成了材料的复印和邮寄。工人们得到了追讨血汗钱的证据，你损失了部分干活的精力。"},
                    {"give_wound": None, "karma": 8, "energy": -25, "hunger": 0, "money": -60, "msg": "你在复印时被清算组的人察觉，对方扣押了你收购的一部分合法库存作为惩罚。你付出了真金白银的代价。"}
                ]
            },
            {
                "text": "把私账扔进仓库的焚烧炉，装作什么也没看见",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "你选择了沉默，账本化为灰烬。没有牵扯进多方的利益纠纷，你安稳地完成了本职工作。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 35, "msg": "清算组的人发现了焚烧痕迹，塞给你几张钞票让你保密。你收下了钱，外面的工人仍在寒风中等待。"}
                ]
            },
            {
                "text": "联系厂长留下的亲信，以销毁账本为筹码勒索封口费",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 160, "msg": "亲信迅速转来了一笔数字可观的封口费。你当着他的面烧掉了账本，完成了这笔肮脏的交易。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 50, "msg": "对方只同意支付极低的价格，并暗示如果不接受就会采取暴力手段。你权衡利弊后收下了这笔少得可怜的钱。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "感知到厂长亲信准备独吞这笔资产的计划，直接向经侦举报并索要悬赏",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 120, "msg": "官方介入冻结了资产，工人的工资有了着落。你通过正规渠道领取了案件线索的悬赏金。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 150, "msg": "你的举报走漏了风声。亲信在被捕前花钱找人砸了你的仓库外墙，你扣除维修费后，净赚了一笔赏金。"}
            ]
        }
    },
    {
        "id": "ev_int4_p1",
        "title": "混淆的服务器主板",
        "desc": "走私船卸下了一批声称是电子废品的无标主机板。你需要在极短时间内判断里面是否混入了可以直接二次销售的高端服务器主板，否则只能按废铁价格卖给回收站。",
        "options": [
            {
                "text": "租用便携式X光检测仪，逐个扫描主板的多层PCB布线结构",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -10, "hunger": 0, "money": -15, "msg": "清晰的透视图让你精准分离了高价值主板。你的硬件鉴定能力得到了大幅锻炼，但支付了仪器租赁费。"},
                    {"give_wound": None, "prof": 20, "energy": -30, "hunger": 0, "money": -75, "msg": "高强度的排查让你头晕眼花，X光辐射的暴露让身体感到极度疲惫，租金支出进一步削减了利润。"}
                ]
            },
            {
                "text": "依靠观察芯片的电容排列规律和板材的重量差进行盲选",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "凭借扎实的行业经验，你快速筛出了服务器主板。这种直觉判断让你对电子统货的敏锐度显著提升。"},
                    {"give_wound": None, "prof": -10, "energy": -15, "hunger": 0, "money": 0, "msg": "相似的板材布局干扰了你的判断，你选错了一大半。你不得不将混杂的货物重新分拣，白白耗费了精力。"}
                ]
            },
            {
                "text": "跳过繁琐的筛选，按照略高于废铁的统货价整体转卖给下家",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 140, "msg": "你利用资金的高速流转赚取了稳定的差价，避免了压货的风险，但也放弃了积累专业知识的机会。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 35, "msg": "下家发现货物品相一般，强行砍去了大部分利润。你只拿到了微薄的转手费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读取船员潜意识中关于货舱特定标识的记忆，直接提取高价值货柜",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 110, "msg": "你通过读取标识直接锁定了包含高端主板的暗箱。这种降维打击的效率让你获得了极高的单笔收益。"},
                {"give_wound": None, "prof": 0, "energy": -25, "hunger": 0, "money": 40, "msg": "精神读取受到了强烈干扰，你花费了大量心力才勉强解出密码。最终只拿到了一点辛苦费，没有获得经验提升。"}
            ]
        }
    },
    {
        "id": "ev_int4_p2",
        "title": "伪造的品牌授权",
        "desc": "下游渠道商要求你提供这批海关尾货的品牌授权证明，否则拒绝大批量接盘。你需要利用手头的旧文件和图像处理软件，拼凑出一份能在短时间内应付初级抽查的虚假文书。",
        "options": [
            {
                "text": "仔细比对不同年份的公章细节，逐像素调整文件噪点与打印墨迹",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -15, "hunger": 0, "money": -20, "msg": "你制作出了一份以假乱真的授权书。你对商业文件的造假流程有了深刻认知，但也消耗了大量精力和眼药水。"},
                    {"give_wound": None, "prof": 20, "energy": -35, "hunger": 0, "money": -65, "msg": "过度的视觉专注让你双眼充血。制作过程中不得不花钱购买了高级字体库，利润受损。"}
                ]
            },
            {
                "text": "套用现成的粗劣模板，将重点放在话术引导上",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "你通过精湛的沟通技巧掩盖了文件的瑕疵，渠道商打消了疑虑。你的灰色运营手段越发熟练。"},
                    {"give_wound": None, "prof": -10, "energy": 0, "hunger": -20, "money": 0, "msg": "对方一眼看穿了模板的粗劣。交易被搁置，你在重新修改文件时错过了饭点，饥饿感逐渐蔓延。"}
                ]
            },
            {
                "text": "直接花钱购买地下黑客伪造好的带有虚假官网链接的高级文件",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 150, "msg": "你用金钱换取了效率。完美的文件促成了这批货物的高价出单，你获得了可观的净收入。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 45, "msg": "黑客坐地起价，拿走了大部分利润。你虽然完成了交易，但仅仅维持了基本的生活开支。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读取渠道商内心的预期底线，出具一份恰好处于‘可信与不可信边缘’的模糊材料",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 130, "msg": "你完美拿捏了对方的心理阈值，用最低的成本促成了交易。这种对人性的精准计算让你的业务能力产生质变。"},
                {"give_wound": None, "prof": 0, "energy": -25, "hunger": 0, "money": 30, "msg": "心理阈值极难控制，你耗费了极大的心力反复试探才勉强达成协议。你感到极其疲惫，收益也大幅缩水。"}
            ]
        }
    },
    {
        "id": "ev_int4_w1",
        "title": "午夜的交易陷阱",
        "desc": "你被约在一个没有监控的地下仓库，与新买家交接一批高价值的违禁电子烟。对方在验货时不断转移你的注意力，同时你余光注意到黑暗中有几个人影正拿着铁棍悄然靠近。",
        "options": [
            {
                "text": "不动声色地按下口袋里的强光手电，趁致盲对方的瞬间夺门而出",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 35, "msg": "你果断的反应让你带着核心货品成功脱逃。你变卖了这部分货物，获得了基础收益。"},
                    {"give_wound": "w_intuition_hypervigilance", "energy": 0, "hunger": 0, "money": 15, "msg": "逃跑时被地上杂物绊倒。虽然避开了致命袭击，但这种濒死的威胁诱发了强烈的惊恐发作，你仅保住了一点定金。"}
                ]
            },
            {
                "text": "大声喝止对方，并假装拨打预先设定好的‘接应团队’电话",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 80, "msg": "空城计奏效了。买家害怕有埋伏，匆忙结清了手头清点好的部分货款后撤离。你赚取了中等利润。"},
                    {"give_wound": "w_intuition_hypervigilance", "energy": 0, "hunger": 0, "money": 0, "msg": "对方看穿了你的虚张声势。铁棍擦着你的肩膀砸在货箱上，你在极度恐慌中丢下部分货物逃离，交感神经濒临崩溃。"}
                ]
            },
            {
                "text": "抽出随身携带的战术甩棍，主动冲向阴影中的伏击者进行威慑！",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 170, "msg": "极其强硬的威慑让伏击者退缩。买家见你是个不好惹的狠角色，乖乖按原价买下了所有货物。你获得了高额利润。"},
                    {"give_wound": "w_intuition_hypervigilance", "energy": 0, "hunger": 0, "money": -30, "msg": "伏击者并没有退缩，你在一片混乱中遭遇了暴力殴打。不仅货物被抢，极度的神经紧绷也留下了深深的创伤。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读取买家的恐惧，报出他暗网交易账号的真实IP以勒索双倍货款",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 190, "msg": "降维式的黑吃黑。买家惊恐万分，不仅喝退了打手，还全额支付了双倍资金。你兵不血刃地完成了收割。"},
                {"give_wound": "w_intuition_hypervigilance", "energy": 0, "hunger": 0, "money": 30, "msg": "对方在极度恐惧下情绪失控，胡乱挥舞武器砸碎了货箱。你虽然全身而退并拿到了补偿，但被这种狂躁的氛围深深影响。"}
            ]
        }
    },
    {
        "id": "ev_int4_w2",
        "title": "查封仓库的警报",
        "desc": "联合执法队突然包围了你正在清点尾货的地下物流园。刺耳的警笛声在密闭的钢筋混凝土空间内回荡，你必须在执法人员破门前，彻底销毁电脑里所有的灰色交易流水。",
        "options": [
            {
                "text": "立刻拔下硬盘，将其浸入旁边备好的强酸废液桶中",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 30, "msg": "物理销毁非常彻底。由于证据不足，你被简单盘问后释放。你用预留的现金维持了运作。"},
                    {"give_wound": "w_eq_depersonalization", "energy": 0, "hunger": 0, "money": 10, "msg": "破门声和警笛引发了深层的心理分离。你在回答盘问时表现得如同木偶，虽然脱身，但情感中枢进入了麻木状态。"}
                ]
            },
            {
                "text": "启动数据覆写程序，在倒计时中快速删除最核心的上线名单",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 75, "msg": "你在最后一秒完成了核心数据的粉碎。上线为了奖励你的忠诚，暗中通过渠道汇入了一笔补偿款。"},
                    {"give_wound": "w_eq_depersonalization", "energy": 0, "hunger": 0, "money": 0, "msg": "覆写未完成门就被踹开。你在高压审讯室里熬了24小时才被取保候审，心理防御机制彻底剥离了你的情绪感知。"}
                ]
            },
            {
                "text": "按下自毁按钮，抱起装有现金的保险箱从通风管道强行撤离",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 160, "msg": "你抛弃了所有带不走的资产，在黑暗的通风管里爬行脱身。保险箱里的现金保证了你极其丰厚的净收益。"},
                    {"give_wound": "w_eq_depersonalization", "energy": 0, "hunger": 0, "money": -40, "msg": "管道中缺氧与幽闭的环境，加上外部的警报声，让你的精神世界彻底崩塌。你虽然逃脱，但丢失了部分现金并陷入严重的心理创伤。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读出领队执法的真实目标只是隔壁商铺，若无其事地打开门配合检查",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 180, "msg": "你通过直觉免去了一场虚惊。执法队只是核对了你的常规执照便去查封了隔壁，你趁机低价接手了隔壁流出的部分货物。"},
                {"give_wound": "w_eq_depersonalization", "energy": 0, "hunger": 0, "money": 25, "msg": "虽然目标不是你，但面对制服与质问的极度伪装，让你产生了严重的人格解体感。你勉强维持了生意，赚取了少量利润。"}
            ]
        }
    },
    {
        "id": "ev_int4_i1",
        "title": "夹缝中的盲盒",
        "desc": "在处理一批被海关罚没的走私高端化妆品时，你撕开其中一个包装异常沉重的纸箱。在厚厚的防震泡沫夹缝中，你摸到了一个未申报的真空塑封袋。里面装着一枚表面呈现出柔和晕彩的天然海水珍珠。",
        "options": [
            {
                "text": "不动声色地将塑封袋滑入袖口，继续正常清点数量",
                "outcomes": [
                    {"give_item": "item_seawater_pearl", "energy": -15, "hunger": 0, "money": -20, "msg": "你高度紧张地完成了转移，因此延误了部分订单的发货时间，损失了些钱，但你完好无损地得到了这枚珍珠。"},
                    {"give_item": "item_seawater_pearl", "energy": -30, "hunger": 0, "money": -60, "msg": "仓库的监控探头转了过来，你被迫用极其扭曲的姿势遮挡视线。你耗费了大量体力，还因为清点错误被扣了款，但保住了东西。"}
                ]
            },
            {
                "text": "利用搬运箱子的死角，迅速将其塞进脚踝处的工装靴里",
                "outcomes": [
                    {"give_item": "item_seawater_pearl", "energy": 0, "hunger": 0, "money": 0, "msg": "你极其老练的动作没有引起任何人的注意。你规避了所有风险，将这件来自深海的礼物收入囊中。"},
                    {"give_item": None, "energy": -10, "hunger": 0, "money": -30, "msg": "靴子里的异物感导致你在搬运时崴了脚。珍珠在混乱中滚落进了下水道格栅，你不仅没拿到，还赔了医药费。"}
                ]
            },
            {
                "text": "拍下照片发送给高端珠宝回收商，准备就地高价变现",
                "outcomes": [
                    {"give_item": None, "energy": 0, "hunger": 0, "money": 150, "msg": "回收商很快派人收走了货物。你的账户里多出了一笔可观的数字，在这个压抑的世界里，现金比浪漫更实际。"},
                    {"give_item": None, "energy": -15, "hunger": 0, "money": -20, "msg": "回收商要求开具来源证明，交易告吹。你在与对方争执时错过了出库的黄金时间，被上游扣减了部分佣金。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "感知到海关内鬼在单据上刻意留下的‘残损标记’，顺理成章地将其划入报废品拿走",
            "outcomes": [
                {"give_item": "item_seawater_pearl", "energy": 0, "hunger": 0, "money": 130, "msg": "你读懂了利益链条上的暗语。你不仅合规地拿走了珍珠，还利用这一漏洞多报废了几个高价商品进行倒卖，大赚一笔。"},
                {"give_item": "item_seawater_pearl", "energy": -10, "hunger": 0, "money": -20, "msg": "虽然拿到了物品，但内鬼察觉到了你的知情，暗中削减了你这批货的优良率。你损失了部分利润，但保住了这件礼物。"}
            ]
        }
    }
],
"eq_1": [
    {
        "id": "ev_eq1_k1",
        "title": "驻足的老人",
        "desc": "一位衣着朴素的老人停在你面前，认真阅读你发给他的“高息理财烂尾楼”宣传单。他从贴身的内兜里掏出一个存折，询问你传单上的销售中心怎么走，说想用养老金给儿子凑个首付。",
        "options": [
            {
                "text": "将他拉到角落，低声告诉他这是一家即将跑路的皮包公司",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -5, "hunger": 0, "money": -15, "msg": "老人半信半疑地离开。主管在监控里看到了你在赶走客户，扣除了你的基本底薪。"},
                    {"give_wound": None, "karma": 8, "energy": -15, "hunger": 0, "money": -30, "msg": "路过的巡场经理听到了你的话，当场撕毁了你的考勤表并将你驱逐出街区。你白干了半天，但老人保住了棺材本。"}
                ]
            },
            {
                "text": "含糊其辞地表示自己只是发传单的兼职，并不了解具体情况",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "你的敷衍让老人产生了疑虑，他摇摇头收起存折走向了公交站。你没有违背良知。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 20, "msg": "旁边另一个发传单的同行趁机凑上来把老人带走了。同行事后分了你20块钱茶水费，你沉默地收下了。"}
                ]
            },
            {
                "text": "满脸堆笑地为他指路，并亲自带他前往销售中心索要人头费",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 100, "msg": "老人刷卡交了定金，销售中心当场用现金结算了你的高额引流提成。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 30, "msg": "老人到现场后发现金额不够被销售轰了出来。你白跑一趟，只拿到了基础的带看辛苦费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读取经理的记忆，向老人指出传单上几个极其隐蔽的法律免责漏洞",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 50, "msg": "你极其专业的剖析让老人惊出一身冷汗。他为了感谢你塞给你几十块钱。经理对你的流失率一无所知。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 80, "msg": "经理发现了你在拆台。你用手里掌握的漏洞要挟他闭嘴，他咬牙给了你一笔封口费，并把你调离了人流量大的区域。"}
            ]
        }
    },
    {
        "id": "ev_eq1_k2",
        "title": "地上的名牌钱包",
        "desc": "一个穿着高档西装的男人极其粗鲁地撞开你，将你递过去的传单打落在地。他快步走远时，一个黑色名牌钱包从他敞开的口袋里滑落，掉在满是传单的柏油路上。",
        "options": [
            {
                "text": "捡起钱包追上那个男人，将其原物奉还",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -8, "hunger": 0, "money": -10, "msg": "你跑出很远才追上他。对方只是冷淡地拿回钱包，没有一句道谢。你耽误了发单进度，但保持了清白。"},
                    {"give_wound": None, "karma": 8, "energy": -20, "hunger": 0, "money": -25, "msg": "你追赶时遗失了一大叠传单，还被男人怀疑你偷看了里面的现金。你受到屈辱并被罚了物料费。"}
                ]
            },
            {
                "text": "将钱包踢到垃圾桶后方的监控死角，假装没有看到",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "你没有捡起它，随后一名保洁员把它扫走了。你继续在烈日下散发着手里的废纸。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 30, "msg": "你在路过时顺脚踩出了几张露在外面的百元大钞，随后将其踢进了下水道。你用这笔钱买了几瓶冰水。"}
                ]
            },
            {
                "text": "用传单作为掩护捡起钱包，将里面的现金全部抽空",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 120, "msg": "你熟练地将厚厚的现金转移到自己口袋，把空钱包扔进了下水道。城市的冷漠让你学会了更冷漠的生存法则。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 20, "msg": "钱包里全是一堆没用的外币和高级会员卡，现金只有可怜的两张零钞。你暗自啐了一口。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "感知到男人对钱包里某张私密名片的恐慌，打电话向其索要高额寻物费",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 90, "msg": "你精准的话术拿捏了他的命门。男人不仅乖乖转账支付了感谢费，还为自己之前的粗鲁道了歉。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 140, "msg": "男人勃然大怒，威胁要报警。你直接把名片拍照发给他，他最终咬牙转来了封口费。你拿到了钱，也染上了灰暗的底色。"}
            ]
        }
    },
    {
        "id": "ev_eq1_p1",
        "title": "城管的巡逻车",
        "desc": "一辆城管的巡逻车突然转过街角，正在对违规散发商业传单的人员进行集中清理。你手里还有厚厚一沓没有发完的健身房传单，一旦被收缴，今天的工资将全部作废。",
        "options": [
            {
                "text": "迅速转身，混入旁边一家快餐店的人流中假装点餐",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -10, "hunger": 0, "money": -15, "msg": "你在快餐店里躲了半个小时，点了一杯最便宜的白水。你学会了如何借助市井掩护自己。"},
                    {"give_wound": None, "prof": 20, "energy": -25, "hunger": 0, "money": -30, "msg": "快餐店经理将你赶了出来，你不得不在后巷里狂奔。极度的体力透支让你双腿发软。"}
                ]
            },
            {
                "text": "把传单反向折叠，装作普通的笔记本夹在腋下平静地走过",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "你极其自然的肢体语言欺骗了巡逻队员。这种强压下的心理素质让你的街头生存能力大幅提升。"},
                    {"give_wound": None, "prof": -10, "energy": 12, "hunger": 0, "money": 0, "msg": "一阵风吹散了几张传单，你被当场警告。传单被没收了一部分，你趁机坐在长椅上休息了一会。"}
                ]
            },
            {
                "text": "将传单全部塞进路边的共享单车车筐，声称自己只是路人",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 60, "msg": "你撇清了关系，并在城管走后继续发单。高效率的甩锅让你提前完成了今天的隐形指标。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 15, "msg": "城管没收了车筐里的物料并对你进行了罚款。你只保留了兜里的一点硬币。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读取带队队员的换班时间，站在他们管辖区域的盲点卡点散发",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 70, "msg": "你像个幽灵般在执法盲区高效作业，传单瞬间发完。这种对规则盲区的把控让你如鱼得水。"},
                {"give_wound": None, "prof": 0, "energy": -20, "hunger": 0, "money": 0, "msg": "区域盲点被另一组协管员临时接管。你不得不花费大量精力进行周旋，最终疲惫地保住了传单。"}
            ]
        }
    },
    {
        "id": "ev_eq1_p2",
        "title": "同行的抢点",
        "desc": "你刚刚占据了地铁口人流量最大的阴凉处，另一个推销英语培训的年轻专员就凑了过来。他用极其挑衅的语气让你让开，并开始用大喇叭掩盖你的声音。",
        "options": [
            {
                "text": "改变话术，专门向他漏掉的边缘人群进行精准推销",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -12, "hunger": 0, "money": -10, "msg": "你通过观察人群动向找到了错位竞争的优势。你的抗压推销技巧获得了极大提升，但口干舌燥。"},
                    {"give_wound": None, "prof": 20, "energy": -25, "hunger": 0, "money": -30, "msg": "长时间在太阳暴晒的边缘区域发单让你感到极度疲惫，部分传单因汗水模糊被报废扣钱。"}
                ]
            },
            {
                "text": "利用面部表情和肢体语言，展现出比他更亲和的营业状态",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "你的微笑和得体的鞠躬在对比下赢得了路人的好感。你成功守住了阵地，业务熟练度增加。"},
                    {"give_wound": None, "prof": -10, "energy": 0, "hunger": -20, "money": 0, "msg": "僵硬的微笑让你显得极其不自然，路人纷纷避开你。你一无所获，在挫败感中感到腹中空空。"}
                ]
            },
            {
                "text": "直接走到旁边，将手里的传单低价转包给路过的拾荒大妈",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 55, "msg": "你放弃了推销，用微小的差价换取了清闲。大妈帮你发完了单子，你提前结了账。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 15, "msg": "大妈拿着传单直接当废纸卖了。你不得不自己掏钱填补主管清点时的空缺。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "听见他对自己长期没有业绩的严重焦虑，几句话彻底击溃他的防线",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 65, "msg": "你的语言如手术刀般精准。对方情绪崩溃，收起喇叭颓然离开。你独占了地铁口，完成了超额的转化。"},
                {"give_wound": None, "prof": 0, "energy": -25, "hunger": 0, "money": 0, "msg": "对方在崩溃边缘选择了向你动手。你在推搡中浪费了大量精力，虽然没受伤，但一整天的情绪都被破坏了。"}
            ]
        }
    },
    {
        "id": "ev_eq1_w1",
        "title": "恶意的驱赶",
        "desc": "你试图向一名满身酒气的壮汉递出一份健身传单。对方不仅没有接，反而破口大骂，极其粗暴地一把将你手里剩余的几百张传单全部打飞在积水的马路上。",
        "options": [
            {
                "text": "低着头连声道歉，蹲在脏水里一张张捡起还能用的传单",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 20, "msg": "你咽下了屈辱，挽回了部分物料损失。路过的好心人塞给你几张零钞以示安慰。"},
                    {"give_wound": "w_eq_social_phobia", "energy": 0, "hunger": 0, "money": 10, "msg": "周围人指指点点的目光如同实质的鞭子抽在你的自尊上。长期的街头羞辱诱发了严重的社交回避症状。"}
                ]
            },
            {
                "text": "保持僵硬的微笑，站在原地默默注视着他离开",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 45, "msg": "你用近乎麻木的平静平息了事态。主管对你不惹事的态度表示认可，没有扣除物料费。"},
                    {"give_wound": "w_eq_facial_spasm", "energy": 0, "hunger": 0, "money": 0, "msg": "在极度愤怒中强行挤出的微笑，让你的面部神经承受了灾难性的压迫，嘴角开始不受控制地痉挛抽搐。"}
                ]
            },
            {
                "text": "抓住他的袖子，提高音量要求他赔偿所有的损毁物料！",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 110, "msg": "你爆发出的决绝态度让醉汉产生了顾忌。他骂骂咧咧地甩出两张钞票息事宁人，你获得了超额补偿。"},
                    {"give_wound": "w_eq_social_phobia", "energy": 0, "hunger": 0, "money": -15, "msg": "醉汉一巴掌将你推倒在泥水里。围观者的冷漠和暴力的双重打击，彻底摧毁了你对人群的最后信任。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读取他害怕自己刚出轨的事被旁边朋友知道的恐慌，低声进行敲诈",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 130, "msg": "极其隐蔽的心理施压。壮汉脸色瞬间惨白，立刻掏出钱包抽出一叠钞票塞给你，落荒而逃。"},
                {"give_wound": "w_eq_social_phobia", "energy": 0, "hunger": 0, "money": 25, "msg": "对方虽然给了钱，但走之前死死盯住你的眼神充满了杀意。这种被潜在暴力锁定的感觉，加剧了你的社交恐惧。"}
            ]
        }
    },
    {
        "id": "ev_eq1_w2",
        "title": "四十度的高温",
        "desc": "正午的柏油马路升腾起扭曲的热浪，地表温度超过了四十度。距离主管来查岗还有半个小时，而你手里还剩下极其厚重的一叠房产宣传册没有发完。",
        "options": [
            {
                "text": "躲进没有空调的公交站台阴影里，向少量路过的人发单",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 25, "msg": "你规避了最猛烈的暴晒。虽然进度缓慢，但最终勉强应付了主管的查岗。"},
                    {"give_wound": "w_eq_facial_spasm", "energy": 0, "hunger": 0, "money": 15, "msg": "闷热的环境和对查岗的焦虑让你面部肌肉极度僵硬。主管批评了你难看的脸色，扣减了部分工资。"}
                ]
            },
            {
                "text": "咬牙站在十字路口完全无遮挡的烈日下，加快发单速度",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 60, "msg": "你凭着顽强的意志在查岗前清空了库存。极高的派单率为你赢得了当天的绩效奖。"},
                    {"give_wound": "w_eq_social_phobia", "energy": 0, "hunger": 0, "money": 0, "msg": "在烈日下产生的轻微中暑与路人不断的冷漠拒绝混合，导致你的神经中枢出现紊乱，看见路人靠近就下意识想呕吐。"}
                ]
            },
            {
                "text": "把宣传册全部塞进路边的绿色垃圾桶，坐在树荫下休息",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 85, "msg": "你巧妙地销毁了证据，并提前拿到了当天的全薪。你坐在长椅上感受着微风，恢复了体力。"},
                    {"give_wound": "w_eq_facial_spasm", "energy": 0, "hunger": 0, "money": -20, "msg": "主管提前到来并翻找了垃圾桶。你不仅面临罚款，在极度尴尬中挤出的强笑更是让你的面部神经受到了损伤。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "得知主管在附近的棋牌室打牌根本不会来，直接收工去快餐店蹭空调",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 90, "msg": "你洞穿了上级的谎言，毫不犹豫地结束了折磨。在冷气充足的快餐店里，你舒适地赚取了全天的底薪。"},
                {"give_wound": "w_eq_social_phobia", "energy": 0, "hunger": 0, "money": 30, "msg": "你在快餐店被其他顾客以极其嫌弃的目光注视和驱赶。这种避无可避的社会性排斥，给你的心理防线打上了死结。"}
            ]
        }
    },
    {
        "id": "ev_eq1_i1",
        "title": "落灰的白瓷坠",
        "desc": "一位踩着高跟鞋、衣着考究的女人从你身边快步走过。她满脸厌烦地挥开你递出的传单，但在她打开名牌手提包拿手机的瞬间，一枚极其精致的白瓷兰花挂坠掉落在了马路边缘的灰尘中。",
        "options": [
            {
                "text": "蹲在尾气弥漫的路边，小心翼翼地将其从泥垢中抠出",
                "outcomes": [
                    {"give_item": "item_porcelain_orchid", "energy": -8, "hunger": 0, "money": -15, "msg": "你花费了精力将其擦拭干净。你被扣除了一点怠工费，但这枚一尘不染的兰花成为了你口袋里唯一的慰藉。"},
                    {"give_item": "item_porcelain_orchid", "energy": -20, "hunger": 0, "money": -40, "msg": "你在车流边缘弯腰时险些被电瓶车撞到。你付出了极大的心理压力和部分被卷走的传单费用，但死死抓住了这枚挂坠。"}
                ]
            },
            {
                "text": "用宣传册做掩护，迅速用脚底将其拨到自己身前捡起",
                "outcomes": [
                    {"give_item": "item_porcelain_orchid", "energy": 0, "hunger": 0, "money": 0, "msg": "你极其熟练地完成了动作。没有任何人注意到这短暂的停顿，你将这件昂贵的小玩意收入囊中。"},
                    {"give_item": None, "energy": -10, "hunger": 0, "money": -25, "msg": "路面的积水让你脚下一滑，挂坠顺着下水道的缝隙彻底掉了进去。你懊恼地整理衣服，又被扣除了罚款。"}
                ]
            },
            {
                "text": "捡起挂坠追上那个女人，索要寻物报酬",
                "outcomes": [
                    {"give_item": None, "energy": 0, "hunger": 0, "money": 120, "msg": "女人嫌弃地用湿巾接过挂坠，从钱包里抽出一张百元大钞扔给了你。你达成了最现实的交易。"},
                    {"give_item": None, "energy": 0, "hunger": 0, "money": -20, "msg": "女人一口咬定是你刚才用传单碰掉了她的东西。不仅没有报酬，你还被迫赔礼道歉才没有被报警处理。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "听见她内心对这件廉价赠品的鄙夷，主动提出帮她‘扔进垃圾桶’",
            "outcomes": [
                {"give_item": "item_porcelain_orchid", "energy": 0, "hunger": 0, "money": 60, "msg": "你的话术完美迎合了她想清理杂物的心理。她不仅把东西给了你，还顺手施舍了你几十块钱零钱。"},
                {"give_item": "item_porcelain_orchid", "energy": 0, "hunger": 0, "money": -15, "msg": "她冷冷地看了你一眼，将挂坠踢到你脚边后离去。你感受到了赤裸裸的阶层践踏，但你还是默默捡起了这朵白瓷兰花。"}
            ]
        }
    }
],
"eq_2": [
    {
        "id": "ev_eq2_k1",
        "title": "绝望的借款人",
        "desc": "你拨通了一个号码，对方是一位正为女儿筹集手术费的母亲。系统的客户画像标注她极易受骗。按照话术，你只需要承诺极低的利息，就能诱导她签下实际上含有高额砍头息的连环贷。",
        "options": [
            {
                "text": "隐晦地提醒她仔细看合同背面的小字条款",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -5, "hunger": 0, "money": -15, "msg": "她听出了你的暗示，最终没有贷款。你被系统判定为无效通话，扣除了部分底薪。"},
                    {"give_wound": None, "karma": 8, "energy": -10, "hunger": 0, "money": -30, "msg": "质检系统捕捉到了违禁词。你被主管拉到走廊训斥并重罚，但那个家庭免于落入更深的深渊。"}
                ]
            },
            {
                "text": "利用线路漏洞，尝试将电话转接给公立银行的咨询台",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "转接成功且没有留下录音。你用技术的手段规避了考核，让她获得了正规的借贷渠道。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 20, "msg": "转接失败，线路被切回了主管的监听台。你只好硬着头皮完成了欺诈推销，提成到账，你在沉默中注视着屏幕上的数字。"}
                ]
            },
            {
                "text": "用无懈可击的话术打消她所有的疑虑，促成签约",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 90, "msg": "合同生效，高额提成汇入你的账户。你关闭了当前客户档案，机械地拨通了下一个号码。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 25, "msg": "她虽然签了字，但系统评估其资质太差，只批下了极少的额度。你仅拿到了微薄的苍蝇腿提成。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读取系统后台代码，发现专门针对特定重症的低息扶贫通道",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 40, "msg": "你利用权限漏洞帮她申请了减免通道。不仅成全了她，你自己也符合合规流程获得了业务受理费。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 60, "msg": "减免申请被主管发现并强行驳回。主管为了堵住你的嘴，给你账户里划拨了一笔额外的绩效金。"}
            ]
        }
    },
    {
        "id": "ev_eq2_k2",
        "title": "天台的倒计时",
        "desc": "在催收线路中，一个长期逾期的年轻人在电话里平静地说他已经站在了天台上。系统要求你必须在一分钟内逼迫他承诺还款，否则将被记为重大工作失误并面临辞退风险。",
        "options": [
            {
                "text": "违背话术规范，尝试和他聊一些无关紧要的生活琐事",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -5, "hunger": 0, "money": -20, "msg": "你拖延了二十分钟，直到听见消防员将他救下的声音。你因为严重超时被系统自动扣除了绩效。"},
                    {"give_wound": None, "karma": 8, "energy": -15, "hunger": 0, "money": -50, "msg": "质检员强行切断了你的线路并对你进行停岗处罚。你不仅面临罚款，也在巨大的心理压力中度过了煎熬的一天。"}
                ]
            },
            {
                "text": "保持通话沉默，用私人手机暗中发送报警短信",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "救援通道被接通。你以‘信号不良’为借口混过了系统的考核期，保住了工作也没有酿成悲剧。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 30, "msg": "短信还没发出去，巡场的组长就站在了你背后。你不得不下达了最后的催收通牒，并拿到了回款提成。"}
                ]
            },
            {
                "text": "冷酷地宣读他的债务将牵连家属的法律条款",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 120, "msg": "他的心理防线彻底崩溃，将最后一点余额转入了对公账户。你获得了高额的大单催收奖金。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 30, "msg": "电话被直接挂断。你未能收回全款，只拿到了基础的拨打费，耳机里只剩下冰冷的忙音。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "感知到他只是被假律师函吓住，指出信件上的伪造漏洞",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 50, "msg": "他听后放弃了轻生的念头。你顺手利用系统漏洞抹平了这笔死账，赚取了财务下发的平账费。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 80, "msg": "系统强行切断并判定你勾结外人。你利用手里的录音反向要挟了质检组长，拿到了一笔封口费离场。"}
            ]
        }
    },
    {
        "id": "ev_eq2_p1",
        "title": "死循环的外呼系统",
        "desc": "公司新上线的自动外呼AI出现了逻辑死循环，导致大量高价值客户被标记为空号。如果不手动介入修改后台的参数，你今天的有效接通率指标将彻底无法完成。",
        "options": [
            {
                "text": "一行行核对代码逻辑，手动捞回被误判的优质客户",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -10, "hunger": -10, "money": 0, "msg": "你对外呼系统的底层算法有了深刻理解，成功达标。但这种高强度的脑力劳动消耗了你大量体力。"},
                    {"give_wound": None, "prof": 20, "energy": -20, "hunger": 0, "money": -40, "msg": "修改参数引发了系统的短暂瘫痪。你不得不留下来无偿加班重启服务器，倒贴了打车费和晚餐钱。"}
                ]
            },
            {
                "text": "使用黑客论坛上的自动化修复脚本进行批量覆盖",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "脚本完美适配了系统。你掌握了自动化外呼的捷径，在极短的时间内完成了今天的拨打指标。"},
                    {"give_wound": None, "prof": -10, "energy": 15, "hunger": 0, "money": 0, "msg": "脚本被防火墙拦截，你的工号被锁定了两个小时。你趁机在工位上补了一觉恢复精力，但失去了学习机会。"}
                ]
            },
            {
                "text": "利用漏洞，把流量导向自己的私人推销链接",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 110, "msg": "你放弃了公司的任务，利用庞大的客户基数赚取了高额的私人返利，获得了可观的净收入。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 25, "msg": "私单转化率极低，你只赚取了一点微薄的点击费。今天的公司指标完全没有完成，面临考核警告。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读取源代码中外包程序员留下的开发注释，找到后门接口",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 80, "msg": "你不仅修复了问题，还借此优化了整个大区的线路池。技术主管对你的效率感到震惊，下发了特别技术奖金。"},
                {"give_wound": None, "prof": 0, "energy": -20, "hunger": 0, "money": 40, "msg": "后门触发了网络安全警报。你耗费了极大的口舌才向安全部门解释清楚，拿到了一点漏洞上报费，但精神极度疲惫。"}
            ]
        }
    },
    {
        "id": "ev_eq2_p2",
        "title": "精明的企业主",
        "desc": "电话那头是一个濒临破产但极其精明的企业主。他对各种贷款套路了如指掌，并开始反向质问你合同里的利率陷阱。拿下他能获得极高的业绩，但若被他套话录音，你将面临起诉。",
        "options": [
            {
                "text": "运用严格的合规术语，与他进行长时间的极限拉扯",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -15, "hunger": 0, "money": -10, "msg": "你绕开了所有的陷阱，对合规话术的掌握达到了新高度。但这让你的嗓子严重发炎，不得不自费买药。"},
                    {"give_wound": None, "prof": 20, "energy": -25, "hunger": 0, "money": -30, "msg": "高强度的对峙让你头痛欲裂。由于单次通话严重超时，你被系统扣除了当天的通话补助费。"}
                ]
            },
            {
                "text": "模仿他的语气，伪装成级别更高的资深金融顾问",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "完美的角色扮演让他放下了戒备。你成功促成了这单高难度的企业贷，推销技巧愈发纯熟。"},
                    {"give_wound": None, "prof": -10, "energy": 0, "hunger": -15, "money": 0, "msg": "伪装被他尖锐的数据问题戳穿。对方怒骂你是骗子并挂断了电话，挫败感让你的胃部产生了一阵痉挛的饥饿感。"}
                ]
            },
            {
                "text": "直接挂断电话，将他的精准信息卖给黑市同行",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 130, "msg": "你放弃了合规推销，将这条高价值的急需资金线索倒卖，获取了极其丰厚的信息差价。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 35, "msg": "黑市同行嫌弃这个客户法律意识太强，大幅压低了收购价。你只拿到了微薄的数据费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读取他潜意识中对一笔未兑现支票的极度焦虑",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 100, "msg": "你看穿了他只需三天过桥资金的真实需求。你精准匹配了短期高息方案，对方别无选择只能接受。你的业务能力发生质变。"},
                {"give_wound": None, "prof": 0, "energy": -25, "hunger": 0, "money": 0, "msg": "他被窥破秘密后极度恐慌，直接销毁了号码。你耗费了大量心力去推演他的弱点，最终一无所获。"}
            ]
        }
    },
    {
        "id": "ev_eq2_w1",
        "title": "恶意的来电",
        "desc": "你拨通了一个‘高意向’号码，但接听的是一个以此为乐的变态。他没有挂断，而是用极其下流和恶毒的语言对你进行了长达十分钟的攻击。质检系统设定了你绝对不能主动挂断客户电话。",
        "options": [
            {
                "text": "调低耳机音量，坐在屏幕前默默忍受时间的流逝",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 25, "msg": "你摘下耳机看着通话时长增加。虽然没有产生业绩，但你熬到了系统判定的最长时限，赚取了底薪。"},
                    {"give_wound": "w_eq_auditory_hallucination", "energy": 0, "hunger": 0, "money": 10, "msg": "漏音依然将那些恶毒的词汇灌入大脑。底线被反复践踏后，你出现了持续的耳鸣和幻听现象。"}
                ]
            },
            {
                "text": "用强硬且不带感情的话术，尝试将其拉回业务流程",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 60, "msg": "你如同机器般的应对让对方觉得无趣而主动挂断。主管对你的情绪管理能力表示认可，发放了额外补贴。"},
                    {"give_wound": "w_eq_auditory_hallucination", "energy": -10, "hunger": 0, "money": 0, "msg": "对方被你的强硬激怒，辱骂升级为人身威胁。你的心理防线被彻底击穿，手脚开始不受控制地发抖。"}
                ]
            },
            {
                "text": "利用技术规则，用不含违禁词的话术对其进行反向嘲讽",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 150, "msg": "对方气急败坏地挂断了电话。你不仅出了口恶气，还因为成功处理了系统里的高危恶意号码拿到了清榜奖金。"},
                    {"give_wound": "w_eq_auditory_hallucination", "energy": 0, "hunger": 0, "money": -40, "msg": "质检系统刚好更新了语义库，判定你违规挑衅客户。你面临了高额罚款，被压抑的愤怒反噬导致了严重的心因性耳鸣。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "通过背景音解析出他的真实身份信息，平静地向其核对住址",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 120, "msg": "对方吓得立刻拉黑了号码。主管以为你使用了某种高超的催收威慑手段，对你进行了现金奖励。"},
                {"give_wound": "w_eq_auditory_hallucination", "energy": 0, "hunger": 0, "money": 20, "msg": "他并未退缩，反而兴奋地扬言要来公司找你。这种被潜在暴力锁定的神经压迫，让你的精神陷入了重度衰弱。"}
            ]
        }
    },
    {
        "id": "ev_eq2_w2",
        "title": "封闭的加班夜",
        "desc": "临近下班，组长锁死了办公区的玻璃门。因为全组总业绩未达标，所有人必须无薪加班到深夜。大厦已经切断了中央空调，闷热的格子间里只有此起彼伏的虚假推销声。",
        "options": [
            {
                "text": "躲进散发着烟味的消防通道，逃避外呼任务",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 20, "msg": "你在楼梯间躲过了最难熬的两个小时。主管开门放人时你混在人群中，勉强保住了基本的全勤费。"},
                    {"give_wound": "w_eq_apathy", "energy": 0, "hunger": 0, "money": -15, "msg": "组长将你揪回工位并当众羞辱。你的情绪彻底宕机，在极度的麻木状态下被扣除了部分工资。"}
                ]
            },
            {
                "text": "灌下劣质功能饮料，在极度亢奋中提高拨打频率",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 75, "msg": "咖啡因刺激着神经，你在机械的连轴转中签下了两单，顺利拿到了额外的加班提成。"},
                    {"give_wound": "w_eq_apathy", "energy": -15, "hunger": 0, "money": 0, "msg": "机械的重复让你失去了对人类语言的理解力。你感到自己变成了一台只会输出代码的机器，情感中枢彻底钝化。"}
                ]
            },
            {
                "text": "破坏路由器电源，制造整层楼的网络瘫痪",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 160, "msg": "网络断开，所有人被迫提前下班。你全身而退，并趁乱带走了几件办公设备转卖，获得了不菲的收益。"},
                    {"give_wound": "w_eq_apathy", "energy": 0, "hunger": 0, "money": -50, "msg": "你操作失误触发了机房警报。保安将你控制在原地，你不仅面临罚款，还在极度的屈辱中陷入了严重的情感解体。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "感知到组长隐瞒妻子即将临产的焦虑，以此为由劝他放人",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 140, "msg": "你精准的话语击中了他的防线，他心烦意乱地提前解散了全组。为了安抚你，他在后台为你划拨了虚拟的达标业绩。"},
                {"give_wound": "w_eq_apathy", "energy": 0, "hunger": 0, "money": 25, "msg": "他被戳中心事后勃然大怒，将你单独留在空荡荡的写字楼里训斥。你在死寂中感到了深深的绝望与情感剥离。"}
            ]
        }
    },
    {
        "id": "ev_eq2_i1",
        "title": "废弃的抵押箱",
        "desc": "主管命令你将一个离职员工留下的装满废旧打印纸的纸箱搬到地下室焚烧站。搬运时底部破裂，在散落的欺诈话术本缝隙中，你看到了一枚带有精致工艺的纯银书签。",
        "options": [
            {
                "text": "用废纸将其包裹，趁系鞋带的机会塞进自己的鞋底",
                "outcomes": [
                    {"give_item": "item_enamel_bookmark", "energy": -5, "hunger": 0, "money": -20, "msg": "坚硬的金属磨破了你的脚踝，你支付了一点药费，但成功将这枚属于上一个时代的精致物品带出了大楼。"},
                    {"give_item": "item_enamel_bookmark", "energy": -15, "hunger": -15, "money": -45, "msg": "为了躲避一楼的随机安检，你在闷热的楼道里多熬了一个小时。饥饿和怠工罚款让你损失惨重，但保住了书签。"}
                ]
            },
            {
                "text": "在监控摄像头的眼皮底下，平静地将其滑入袖管",
                "outcomes": [
                    {"give_item": "item_enamel_bookmark", "energy": 0, "hunger": 0, "money": 0, "msg": "教科书般的心理素质。监控人员只看到你弯腰捡起了一张纸，你毫发无伤地获得了这件礼物。"},
                    {"give_item": None, "energy": -15, "hunger": 0, "money": -30, "msg": "动作出现了破绽。保安在出门时拦下了你，你不仅交出了书签，还被扣除了当日的奖金作为惩罚。"}
                ]
            },
            {
                "text": "拍照联系二手回收APP，在地下室当场变现",
                "outcomes": [
                    {"give_item": None, "energy": 0, "hunger": 0, "money": 130, "msg": "平台的跑腿人员很快在后门完成了交接。你将这件艺术品换成了维持生存的冰冷钞票。"},
                    {"give_item": None, "energy": 0, "hunger": 0, "money": -20, "msg": "由于无法提供购买凭证，平台判定其为高风险物品并冻结了交易。你不仅没赚到钱，还搭上了注册会员的手续费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "察觉这箱东西其实是主管想要销毁的违规受贿证据",
            "outcomes": [
                {"give_item": "item_enamel_bookmark", "energy": 0, "hunger": 0, "money": 80, "msg": "你毫无顾忌地拿走了书签，甚至从箱子底部的废纸里翻出了几张不记名的消费卡。这成为了你额外的收获。"},
                {"give_item": "item_enamel_bookmark", "energy": -20, "hunger": 0, "money": -35, "msg": "箱子里藏有微型定位器。你虽然靠直觉拔掉了芯片，但反追踪的过程耗费了大量精力，并自掏腰包掩盖了行踪。"}
            ]
        }
    }
],
"eq_3": [
    {
        "id": "ev_eq3_k1",
        "title": "塞过来的存折",
        "desc": "一位患有轻度认知障碍的老妇人将你错认成她远在外地的儿子。她将一本磨损的存折塞进你手里，念叨着这是给你凑的首付钱。",
        "options": [
            {
                "text": "翻找她的随身物品，联系家属将其接走",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -10, "hunger": 0, "money": -15, "msg": "家属到达现场接走了老人。你耗费了沟通精力，并被扣除了该时段未带客的底薪。"},
                    {"give_wound": None, "karma": 8, "energy": -20, "hunger": 0, "money": -40, "msg": "家属在电话中将你判定为诈骗人员并报警。你花费了时间配合核实身份，并被公司以引发纠纷为由罚款。"}
                ]
            },
            {
                "text": "将存折交给会场的安保人员代为保管",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "安保处收走了存折。你回到了指定岗位，继续执行分发宣传页的任务。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 25, "msg": "安保人员私下扣留了存折，并向你支付了部分跑腿费。你收下了这笔现金。"}
                ]
            },
            {
                "text": "引导她签下理疗仪购买合同，划扣存折余额",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 160, "msg": "销售流程合规完成。财务系统确认入账，你获取了该笔大额销售的高比例提成。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 40, "msg": "密码输入错误导致扣款失败。交易中止，你仅获得了基础的意向客户登记费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "调取老人的户籍数据，向反诈中心提交该销售网点的线索",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 100, "msg": "警方突击核查了会场资质。你通过匿名渠道获得了线索奖励金，老人被移交至社区安置。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 130, "msg": "举报操作被讲师察觉。讲师调用备用金要求你立刻将老人转移出监控区，你收取了资金并执行了指令。"}
            ]
        }
    },
    {
        "id": "ev_eq3_k2",
        "title": "揭穿骗局的家属",
        "desc": "一名年轻人冲进会场，拿着成分化验单向台下的老人们说明这些昂贵的理疗仪只是一堆塑料。讲师在台上向你打手势，要求平息事态。",
        "options": [
            {
                "text": "假装设备短路，切断麦克风与投影仪的总电源",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -10, "hunger": 0, "money": -20, "msg": "现场陷入黑暗与混乱，年轻人趁机散发了复印件。你因设备维护不当被扣减了当班工资。"},
                    {"give_wound": None, "karma": 8, "energy": -25, "hunger": 0, "money": -50, "msg": "安保人员迅速恢复了供电并控制了局面。你被判定为严重失职，承担了罚款与加班清理场地的处罚。"}
                ]
            },
            {
                "text": "退至会场监控死角，低头整理剩余的免费鸡蛋",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "你避开了冲突中心。年轻人被安保拖出会场，你的日常工作没有受到干扰。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 30, "msg": "主管下发了维稳补贴以安抚现场员工情绪。你签收了这笔额外发放的现金。"}
                ]
            },
            {
                "text": "抢过话筒，指认该年轻人是竞争对手雇佣的商业间谍",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 180, "msg": "话术引导成功维持了台下的信任。现场秩序恢复，讲师当场结算了危机处理奖金。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 45, "msg": "年轻人用手机记录了你的工牌信息。你领取了讲师的跑腿费，但个人信息面临被网络曝光的风险。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "识别出对方追回本金的单一诉求，利用系统权限为其办理退款",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 90, "msg": "退款流程平息了物理冲突。你通过修改退货损耗账目，截留了部分运营资金。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 140, "msg": "财务系统拦截了异常退款。你利用虚报物料的方式提取了等额资金转入自己账户，年轻人被安保驱逐。"}
            ]
        }
    },
    {
        "id": "ev_eq3_p1",
        "title": "警惕的提问者",
        "desc": "一位退休教师对产品的功效提出了严密的逻辑质疑。周围老人的购买意向出现动摇，销售转化率数据开始停滞。",
        "options": [
            {
                "text": "使用密集的伪科学术语，与其进行正面的逻辑辩论",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -15, "hunger": 0, "money": -20, "msg": "高密度的信息输出暂时压制了对方的发言。你的行业话术体系得到了实战验证，但精力消耗显著。"},
                    {"give_wound": None, "prof": 20, "energy": -30, "hunger": 0, "money": -60, "msg": "辩论暴露了产品底层的逻辑漏洞。该区域的转化率归零，你被扣除了当日的销售底薪。"}
                ]
            },
            {
                "text": "避开专业论证，转向夸赞其求真精神并赠送双份礼品",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "情绪抚慰有效转移了对方的注意力。现场气氛缓和，你的控场技巧得到了提升。"},
                    {"give_wound": None, "prof": -10, "energy": -15, "hunger": 0, "money": 0, "msg": "对方拒绝接受礼品并退场。你在产品推介环节出现了空档，在此期间恢复了部分体力。"}
                ]
            },
            {
                "text": "安排会场内的内部人员高声分享康复案例，淹没质疑声",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 150, "msg": "群体效应重新确立了销售导向。你放弃了技术推销，依靠氛围营造获取了高额的业绩提成。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 35, "msg": "内部人员的表演缺乏真实度。仅有极少数人提交了订金，你拿到了微薄的基础分红。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "捕捉其子女长期缺位的孤独状态，切换为情感陪伴模式进行推销",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 130, "msg": "情感切入越过了理智防御机制。你成功签署了高额订单，针对特定人群的销售能力发生质变。"},
                {"give_wound": None, "prof": 0, "energy": -25, "hunger": 0, "money": 0, "msg": "对方的情感防备阈值极高。试探过程耗费了大量心力，最终未能达成任何实质性交易。"}
            ]
        }
    },
    {
        "id": "ev_eq3_p2",
        "title": "滞销的理疗仪",
        "desc": "库房积压了一批标价数万元的滞销理疗仪。讲师要求在接下来的环节中，通过一对一的跟进处理掉这些库存以回笼资金。",
        "options": [
            {
                "text": "针对名单上的慢性病群体，进行病情恶化风险的恐吓营销",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -15, "hunger": 0, "money": -25, "msg": "对健康风险的放大促成了销售转化。你熟练掌握了施压技巧，但长时间的输出导致了明显的疲劳。"},
                    {"give_wound": None, "prof": 20, "energy": -35, "hunger": 0, "money": -65, "msg": "高压推销导致部分客户出现躯体不适症状。你垫付了应急药物费用，体力严重透支。"}
                ]
            },
            {
                "text": "利用化学试剂道具，进行酸碱度变色的视觉实验演示",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "视觉冲击取代了复杂的原理解释。演示流程执行顺利，你对道具辅助营销的把控更加精准。"},
                    {"give_wound": None, "prof": -10, "energy": 15, "hunger": 0, "money": 0, "msg": "试剂氧化失效导致演示无反应。客户散去后，你在空闲时间坐在角落休息，恢复了部分体力。"}
                ]
            },
            {
                "text": "承诺购机即可获赠十年的免费粮油，先促成首付款打款",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 160, "msg": "超额的虚假承诺带来了极高的转化率。大笔提成汇入账户，后续的履约问题被无限期搁置。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 40, "msg": "客户要求签署具备法律效力的附加协议。交易未能推进，你仅获得了基础的沟通时长费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "分析客户对通货膨胀的焦虑，将理疗仪包装成具备保值属性的医疗资产",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 140, "msg": "投资概念的置换契合了客户的心理需求。库存被迅速清空，讲师下发了特别清仓奖金。"},
                {"give_wound": None, "prof": 0, "energy": -25, "hunger": 0, "money": 0, "msg": "资产包装的逻辑过于繁琐。你在长时间的解说中耗尽了脑力，未能建立有效的购买动机。"}
            ]
        }
    },
    {
        "id": "ev_eq3_w1",
        "title": "突发的心梗",
        "desc": "在气氛狂热的促销环节中，一位老人捂住胸口倒地。讲师未停止背景音乐，通过耳麦命令你立刻将其拖至无监控的后楼梯间，以维持现场的成交氛围。",
        "options": [
            {
                "text": "拨打急救电话，随后撤离会场中心区域",
                "outcomes": [
                    {"give_wound": None, "energy": -5, "hunger": 0, "money": 35, "msg": "急救中心接到了呼叫。你失去了该时段的销售提成，但领取了正常的基础出勤底薪。"},
                    {"give_wound": "w_eq_moral_injury", "energy": -10, "hunger": 0, "money": 15, "msg": "你在撤退时避开了倒地的区域。音乐声与急救缺位的场景诱发了严重的道德创伤，你领取了部分补偿金。"}
                ]
            },
            {
                "text": "在过道处就地进行心肺复苏，并疏散周围人群",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 75, "msg": "老人恢复了基础生命体征。公司为切断舆论发酵的可能，向你发放了一笔应急处理封口费。"},
                    {"give_wound": "w_eq_compassion_fatigue", "energy": -5, "hunger": 0, "money": 0, "msg": "其他员工无视了急救过程并继续推销。这种极端的环境反差导致你的情感认知机制出现了器质性抑制。"}
                ]
            },
            {
                "text": "执行指令，将人拖入楼梯间后返回发放赠品",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 190, "msg": "现场的抢购未受实质性影响。讲师在资金结算时，为你额外下发了高额的特殊执行提成。"},
                    {"give_wound": "w_eq_moral_injury", "energy": 0, "hunger": 0, "money": -30, "msg": "延误救治导致院方下达了病危通知。你面临了家属的追责扣款，深层的认知失调引发了持续的神经性异常放电。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "判断讲师试图规避责任的意图，大声呼叫物业安保接手",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": -5, "hunger": 0, "money": 150, "msg": "物业安保介入并承担了现场的处置责任。你隔离了公司的风险，获得了管理层下发的现金嘉奖。"},
                {"give_wound": "w_eq_compassion_fatigue", "energy": -10, "hunger": 0, "money": 20, "msg": "物业在推诿中与你发生肢体接触。你在倒地后被送医检查，情感反馈中枢在混乱中进入了防御性钝化。"}
            ]
        }
    },
    {
        "id": "ev_eq3_w2",
        "title": "堵门的家属",
        "desc": "几名手持钝器的家属堵住了社区礼堂的后门。他们要求全额退还母亲消费的五万元养老金，否则将砸毁现场的讲台设备。",
        "options": [
            {
                "text": "退入员工更衣室，反锁房门等待警方出警",
                "outcomes": [
                    {"give_wound": None, "energy": -5, "hunger": 0, "money": 40, "msg": "警方抵达并驱散了人群。你规避了正面冲突，按时签收了当天的出勤工资。"},
                    {"give_wound": "w_eq_moral_injury", "energy": -10, "hunger": 0, "money": 15, "msg": "在狭小的更衣室中听着外部的打砸声，职业行为与底层道德的冲突引发了急性神经递质紊乱。"}
                ]
            },
            {
                "text": "摘下工作牌，伪装成大楼物业人员上前交涉",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 85, "msg": "身份伪装成功安抚了对方并争取了撤退时间。讲师安全转移，你获得了安保护送奖金。"},
                    {"give_wound": "w_eq_compassion_fatigue", "energy": -5, "hunger": 0, "money": 0, "msg": "交涉过程中必须持续否认真实的雇佣关系。长期的情感压抑与虚假面具导致了深度的共情机能受损。"}
                ]
            },
            {
                "text": "站在最前方，使用法律名词判定对方涉嫌寻衅滋事",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 180, "msg": "强硬的威慑迫使家属放弃了物理破坏。危机解除，公司高层对现场控制力下发了巨额维稳提成。"},
                    {"give_wound": "w_eq_moral_injury", "energy": 0, "hunger": 0, "money": -40, "msg": "家属情绪失控砸碎了玻璃门。你承受了飞溅碎片的物理创伤，并被公司以激化矛盾为由执行了罚款扣除。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "分析其收回本金的核心诉求，从备用金中抽取小额款项进行部分退赔",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 170, "msg": "小额资金阻断了事态的恶化。你截留了剩余的平账预算，并作为事件解决者获得了奖励。"},
                {"give_wound": "w_eq_compassion_fatigue", "energy": -10, "hunger": 0, "money": 25, "msg": "退赔未能达到对方的心理预期。在持续的指责与推搡中，你耗费了大量心力，边缘系统反馈阈值显著升高。"}
            ]
        }
    },
    {
        "id": "ev_eq3_i1",
        "title": "遗落的银锁",
        "desc": "会场清场后，在清理地面的废纸和瓜子壳时，你发现一张折叠椅的底座缝隙里卡着一枚纯银长命锁。它的表面保持着光洁，没有沾染现场的杂乱气息。",
        "options": [
            {
                "text": "使用螺丝刀，拆卸折叠椅的底部铰链将其完整取出",
                "outcomes": [
                    {"give_item": "item_sandalwood_comb", "energy": -10, "hunger": 0, "money": -20, "msg": "拆卸过程占用了休息时段，你被扣减了少许清场考核费。你获得了这件完好的物品。"},
                    {"give_item": "item_sandalwood_comb", "energy": -25, "hunger": 0, "money": -50, "msg": "复杂的结构消耗了体力，椅子在拆卸中发生物理形变。你支付了折损赔偿，但拿到了物品。"}
                ]
            },
            {
                "text": "将废弃的宣传海报卷成细条，尝试将其挑出缝隙",
                "outcomes": [
                    {"give_item": "item_sandalwood_comb", "energy": 0, "hunger": 0, "money": 0, "msg": "纸条准确切入了挂环的受力点。你顺利提取了物品，没有产生额外的资源消耗。"},
                    {"give_item": None, "energy": -10, "hunger": 0, "money": -30, "msg": "物品掉入了金属底管的内部盲区。你未能取出该物品，并因清理区域缓慢被处以罚款。"}
                ]
            },
            {
                "text": "将其留在原处，连同损坏的椅子按废金属卖给回收站",
                "outcomes": [
                    {"give_item": None, "energy": 0, "hunger": 0, "money": 130, "msg": "回收站根据材质重量给出了较高的结算单价。你将这批废品转化为了账面现金。"},
                    {"give_item": None, "energy": -10, "hunger": 0, "money": -25, "msg": "回收站老板以夹杂非金属杂物为由下调了收购价。你花费了搬运时间，收益低于预期。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "注意到清洁工的视线，用两箱未发完的赠品鸡蛋换取该区域的清理权",
            "outcomes": [
                {"give_item": "item_sandalwood_comb", "energy": 0, "hunger": 0, "money": 80, "msg": "清洁工接受了物资置换。你合规地拿走了物品，并顺带将剩余的几项物资折现。"},
                {"give_item": "item_sandalwood_comb", "energy": -15, "hunger": 0, "money": -35, "msg": "清洁工在搬运物资时撞翻了你的维修箱。你自费购置了损坏的工具，最终拿到了物品。"}
            ]
        }
    }
],
"eq_4": [
    {
        "id": "ev_eq4_k1",
        "title": "重病家属的汇款",
        "desc": "屏幕那头的女人深信了你扮演的‘海归高管’人设，正准备将原本用于支付家人手术费的救命钱转入你提供的虚假投资平台。系统的监控程序正在实时扫描你的聊天记录。",
        "options": [
            {
                "text": "用极其隐晦的错别字组合，在日常问候中暗示平台存在风险",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -10, "hunger": 0, "money": -20, "msg": "她看懂了暗示中止了汇款。你保住了她的救命钱，但因为客户流失被主管罚没了一部分底薪。"},
                    {"give_wound": None, "karma": 8, "energy": -15, "hunger": 0, "money": -50, "msg": "质检系统捕捉到了异常的数据流断层。你不仅被罚款，还被勒令写下长篇检讨，身心俱疲。"}
                ]
            },
            {
                "text": "将该账号的归属权转移给旁边的同事，借口自己需要去洗手间",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "你通过物理逃避保全了自己不直接参与这起悲剧，在洗手间的镜子前站了很久。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 30, "msg": "同事果断收网完成了诈骗，事后分给你一笔线索介绍费。你看着账单数字，选择了沉默。"}
                ]
            },
            {
                "text": "无视她的处境，使用最高级别的催单话术逼迫她立刻转账",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 160, "msg": "资金瞬间入账洗白。你完成了完美的收割，公司下发了巨额的单笔提成。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 35, "msg": "转账触发了银行的防诈骗风控机制被拦截。你费尽心思只拿到了基础的互动费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "截取系统的资金通道代码，将款项重定向至某个真实的海外慈善基金账户",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 60, "msg": "你利用代码漏洞做了一次罗宾汉，并在伪造退款记录时截留了小部分技术费。她的钱最终去向了干净的地方。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 80, "msg": "主管察觉了资金流向异常，为了掩盖系统漏洞强行抹平了账目。你被发了一笔封口费，调离了高净值客户组。"}
            ]
        }
    },
    {
        "id": "ev_eq4_k2",
        "title": "新人的逃亡",
        "desc": "坐在你旁边的新人承受不住每天诈骗带来的心理崩溃，递给你一张写着大门电子锁密码的纸条，乞求你帮他在午夜交接班时吸引守卫的注意力。",
        "options": [
            {
                "text": "在交接班时故意打翻整桶饮用水，制造前台区域的混乱",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -10, "hunger": 0, "money": -15, "msg": "新人趁乱成功消失在夜色中。你承担了破坏公物的罚款，并在打扫水渍中耗费了精力。"},
                    {"give_wound": None, "karma": 8, "energy": -15, "hunger": 0, "money": -60, "msg": "守卫在封锁线边缘抓住了他。你作为同伙被扣除了一周的薪水，并在全组会议上受到了严厉警告。"}
                ]
            },
            {
                "text": "收下纸条但不做任何承诺，将自己的终端屏幕偏向他的视线死角",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "你用冷漠掩饰了纵容，他凭借自己的运气溜了出去。你没有惹上任何麻烦。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 40, "msg": "他因为极度恐惧中途放弃了逃跑，反而向主管举报了你知情不报。主管用扣下他的工资奖励了你的‘忠诚’。"}
                ]
            },
            {
                "text": "立刻按下工位底部的安保警报器，将纸条交给主管",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 170, "msg": "新人被几个壮汉拖进了地下室。主管高度赞扬了你的觉悟，把新人账户里的佣金全部划给了你。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 45, "msg": "主管认为你也是不安分分子，只给了极少的线人费，并加派了守卫盯着你们这个区域。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读取监控室值班人员的视觉盲区规律，规划出一条绝对安全的撤离动线",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 70, "msg": "你像幽灵的导航员一样指引他离开了大楼。顺手清理他的工位时，你拿走了他留作谢礼的备用现金。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 90, "msg": "动线被临时加派的巡逻打断。你用准备好的假账本伪造了他卷款潜逃的假象，逼迫主管花钱买你的闭嘴。"}
            ]
        }
    },
    {
        "id": "ev_eq4_p1",
        "title": "盘问的猎物",
        "desc": "一个高净值客户对你推销的虚假加密货币平台产生了严重怀疑。他抛出了大量关于区块链底层协议与量化对冲模型的核心问题，试图验证你的人设。",
        "options": [
            {
                "text": "利用搜索工具，快速查阅专业金融研报并逐字生成完美的解答",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -15, "hunger": 0, "money": -20, "msg": "你通过高强度的信息检索填补了知识盲区，成功打消了对方的疑虑，但由于回复超时被系统扣减了效率分。"},
                    {"give_wound": None, "prof": 20, "energy": -25, "hunger": 0, "money": -50, "msg": "极其烧脑的技术对抗耗尽了你的精力，最终对方依然没有打款。你不仅一无所获，还被扣除了通信费。"}
                ]
            },
            {
                "text": "避开技术问题，展现出被不信任冒犯的高傲态度进行情感施压",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "心理操控大获成功。对方为了挽回这段‘关系’停止了追问，你对人性的弱点有了更深的掌控。"},
                    {"give_wound": None, "prof": -10, "energy": 10, "hunger": 0, "money": 0, "msg": "对方看穿了PUA话术并直接拉黑了你。你失去了这条大鱼，在挫败中瘫坐在工位上休息。"}
                ]
            },
            {
                "text": "将聊天权限转交给负责技术的黑客组，自己坐收极低的基础提成",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 150, "msg": "黑客组接管后顺利拿下了大单。你通过资源分配赚取了轻松的提成，但错失了提升业务能力的机会。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 40, "msg": "黑客组也未能搞定客户。你只拿到了微薄的线索流转费，一无所获。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读出他近期在真实股市惨败的焦虑，直接抛出精准的虚假回本方案",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 120, "msg": "你绕过了所有理性防御，直接刺中了他的贪婪和恐慌。极其高效的转化让你获得了当天的最高奖励。"},
                {"give_wound": None, "prof": 0, "energy": 0, "hunger": -25, "money": 0, "msg": "你的试探过于尖锐，触碰到了他极端的防备心理。他在对线中冻结了所有资金，你消耗了巨大的精力却空手而归。"}
            ]
        }
    },
    {
        "id": "ev_eq4_p2",
        "title": "封禁的账号池",
        "desc": "平台突然升级了反诈风控算法，你手里养了半年的八十个虚假名媛账号被批量冻结。必须在设备IP被彻底拉黑前，完成申诉验证并导出目标客户名单。",
        "options": [
            {
                "text": "手动挂载多重代理节点，提交伪造的身份证明逐一进行申诉",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -10, "hunger": 0, "money": -25, "msg": "你在争分夺秒的对抗中保住了核心数据。高强度的规避操作提升了你的技术水平，但垫付了高昂的节点代理费。"},
                    {"give_wound": None, "prof": 20, "energy": -20, "hunger": 0, "money": -60, "msg": "大部分账号依然未能解封。你白白损失了购买伪造证件的资金，在极度的疲惫中接受了现实。"}
                ]
            },
            {
                "text": "运行高风险的自动化提取脚本，强行抓取缓存中的通讯录",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "脚本完美避开了防火墙拦截。你的自动化应对能力得到大幅强化，客户名单完好无损。"},
                    {"give_wound": None, "prof": -10, "energy": -20, "hunger": 0, "money": 0, "msg": "脚本触发了警报机制，剩余的缓存数据被彻底清空。你看着崩溃的屏幕，精神力陷入极度低谷。"}
                ]
            },
            {
                "text": "放弃旧账号，直接从黑产渠道高价买入新的一批已预热账号",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 140, "msg": "资本的力量解决了技术问题。你迅速复工并完成了当天的指标，赚取的奖金远超购买账号的成本。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 30, "msg": "黑产渠道提供的账号质量极差，很快再次被封。你勉强赚回成本，没有任何业务上的收获。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "洞悉风控算法对企业认证账号的白名单机制，篡改底层数据标识",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 110, "msg": "你的数据伪装直接骗过了算法的核心。不仅账号全部解封，还获得了更高的信任权重，主管为你下发了技术奖金。"},
                {"give_wound": None, "prof": 0, "energy": -30, "hunger": 0, "money": 0, "msg": "底层数据篡改引发了系统的不稳定，你在极度焦虑中抢修了数个小时，最终保住了账号，但彻底透支了心力。"}
            ]
        }
    },
    {
        "id": "ev_eq4_w1",
        "title": "血腥的视频",
        "desc": "你点开了一个目标的聊天框，对方并没有回复常规的问候，而是发送了一段极其血腥残忍的虐待视频。这是反诈黑客对诈骗团伙发起的反向精神攻击。",
        "options": [
            {
                "text": "立刻关闭显示器，按照流程将该号码上报给技术部屏蔽",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 30, "msg": "你机械地执行了规范，拿到了发现恶意干扰的常规奖励。"},
                    {"give_wound": "w_eq_dissociation", "energy": 0, "hunger": 0, "money": 15, "msg": "那不到一秒的画面深深烙印在你的视网膜上。强烈的生理不适引发了解离症状，你拿到了微薄的补偿。"}
                ]
            },
            {
                "text": "在关闭前，快速截取视频源文件的元数据以追踪发送者",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 80, "msg": "你成功提取了信息并移交安全组，获得了不菲的悬赏金。你的理智战胜了恐惧。"},
                    {"give_wound": "w_eq_dissociation", "energy": 0, "hunger": 0, "money": 0, "msg": "直视这种非人画面的时间过长，你的共情机制为了自保彻底断裂。你不仅没拿到赏金，还在极度的麻木中度过了一天。"}
                ]
            },
            {
                "text": "利用黑客工具反向注入木马，摧毁对方的电脑终端！",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 180, "msg": "你冷酷的反击彻底瘫痪了反诈者的设备。高层对你的狠辣非常赞赏，发放了极其丰厚的报酬。"},
                    {"give_wound": "w_eq_dissociation", "energy": 0, "hunger": 0, "money": -20, "msg": "对方的技术远高于你，瞬间锁死了你的操作台并弹出了更多猎奇图像。你的自我意识在持续冲击中彻底崩塌，还被扣除了设备维修费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "感知到对方的真实身份只是一名愤怒的学生，用自动回复机器人进行冷处理",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 150, "msg": "你兵不血刃地化解了危机，并将其标记为无价值账户。主管以为你处理了高级威胁，发放了额外的奖金。"},
                {"give_wound": "w_eq_dissociation", "energy": 0, "hunger": 0, "money": 20, "msg": "机器人的冷处理激怒了对方，发送了更密集的恐怖信息。你虽然拿到了补偿，但长期的心理压抑让你走向了解离。"}
            ]
        }
    },
    {
        "id": "ev_eq4_w2",
        "title": "封闭的通宵杀猪盘",
        "desc": "主管锁死了大门，要求全组必须在接下来的四十八小时内连轴转，直到把一个身家千万的海外客户彻底‘杀’掉。狭窄的房间里烟雾缭绕，充满着虚伪的笑声和键盘敲击声。",
        "options": [
            {
                "text": "靠灌下几瓶廉价的功能饮料，像丧尸一样机械地完成最低回复指标",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 40, "msg": "你熬过了漫长的时间，拿到了基础的加班费。你没有在这场狂欢中迷失自己。"},
                    {"give_wound": "w_eq_affective_blockade", "energy": 0, "hunger": 0, "money": 10, "msg": "高压、缺氧与虚假情感的高频输出，让你的大脑开启了自我保护。你彻底失去了对真实情绪的感知能力。"}
                ]
            },
            {
                "text": "主动接过核心话术控制权，用最猛烈的心理暗示加速收网",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 95, "msg": "你的主导让大鱼提前咬钩，大门提前解锁。你拿到了厚厚的抽成信封。"},
                    {"give_wound": "w_eq_affective_blockade", "energy": 0, "hunger": 0, "money": 0, "msg": "极度的情绪投射抽干了你的灵魂。收网后，你感到前所未有的空虚和麻木，神经递质陷入了长期的枯竭。"}
                ]
            },
            {
                "text": "剪断主控路由器的网线，制造大范围断网事故强行终止加班",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 190, "msg": "断网导致主管被迫解散人员。你利用混乱截取了一部分散单的佣金，带着丰厚的战利品全身而退。"},
                    {"give_wound": "w_eq_affective_blockade", "energy": 0, "hunger": 0, "money": -30, "msg": "你被主管当场抓获。在全组人的注视下，你被暴打并罚跪。极度的屈辱让你的情感防御机制被完全摧毁。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读取主管其实害怕被跨境反洗钱中心盯上的顾虑，暗示目标资金存在黑钱风险",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 180, "msg": "你的警告切中了要害。主管惊恐地叫停了行动，不仅给你发了巨额的‘风险顾问费’，你们也提前下班。"},
                {"give_wound": "w_eq_affective_blockade", "energy": 0, "hunger": 0, "money": 30, "msg": "主管虽然叫停了行动，但也怀疑你的忠诚。这种长期处于算计与反算计中的高度紧绷，彻底阻断了你的情感回路。"}
            ]
        }
    },
    {
        "id": "ev_eq4_i1",
        "title": "收缴的私人物品",
        "desc": "一群刚被骗来边境的年轻人被强行收缴了所有的私人物品。在主管随意丢弃的垃圾袋边缘，你看到了一枚没有被注意到的玉石挂件。",
        "options": [
            {
                "text": "用脚踩住它，假装系鞋带将其滑入裤腿",
                "outcomes": [
                    {"give_item": "item_ice_jade_leaf", "energy": -10, "hunger": 0, "money": -20, "msg": "粗糙的动作让你崴了脚，你支付了部分药费，但成功将这枚纯粹的冰种翡翠藏了下来。"},
                    {"give_item": "item_ice_jade_leaf", "energy": -20, "hunger": 0, "money": -60, "msg": "旁边的打手发现了端倪。你被迫交了一大笔罚款才保住了这件物品，代价惨痛。"}
                ]
            },
            {
                "text": "趁着所有人被要求双手抱头的混乱瞬间，用极快的手法将其顺走",
                "outcomes": [
                    {"give_item": "item_ice_jade_leaf", "energy": 0, "hunger": 0, "money": 0, "msg": "完美的手法，没有引起任何涟漪。你毫无代价地得到了这件极其珍贵的礼物。"},
                    {"give_item": None, "energy": -15, "hunger": 0, "money": -30, "msg": "你失手了，挂件掉进了下水道缝隙里。你不仅没拿到东西，还因为动作异常被扣了当月的绩效。"}
                ]
            },
            {
                "text": "指着地上的东西，向主管要求将其作为自己带新人的奖励",
                "outcomes": [
                    {"give_item": None, "energy": 0, "hunger": 0, "money": 140, "msg": "主管懒得理会这种非现金的杂物，直接折算成了一笔丰厚的奖金打给你。你选择了实实在在的利益。"},
                    {"give_item": None, "energy": 0, "hunger": 0, "money": -20, "msg": "主管发现这是上好的翡翠，当场没收并斥责了你的贪婪，扣除了你的部分薪水。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "听见主管心里对新人的忌惮，主动提议没收有尖锐边缘的物品以防自残",
            "outcomes": [
                {"give_item": "item_ice_jade_leaf", "energy": 0, "hunger": 0, "money": 110, "msg": "正中下怀的提议！主管赞赏你的手段，不仅让你负责处理这枚尖锐的挂坠，还给了你一笔管理费。"},
                {"give_item": "item_ice_jade_leaf", "energy": -10, "hunger": 0, "money": -30, "msg": "主管虽然同意让你处理，但他转头就因为怀疑你暗藏私心而扣了你的纪律考核分。你拿到了物品，却损失了金钱。"}
            ]
        }
    }
],
"iq_1": [
    {
        "id": "ev_iq1_k1",
        "title": "违禁的求救信号",
        "desc": "在审核一段被算法标记为“血腥暴力”的视频时，你发现受害者在被施暴前，用眨眼的频率敲击了一段摩斯密码，这疑似是真实的绑架求救信号。按照公司规定，该类高危视频必须直接封存删除，禁止私自转存或向外通报。",
        "options": [
            {
                "text": "使用私人备用手机录下前五秒的求救画面，匿名发送给警方",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -5, "hunger": 0, "money": -15, "msg": "你耗费了部分精力清除了发送痕迹，由于操作缓慢被系统扣除了一点计时工资。视频传了出去。"},
                    {"give_wound": None, "karma": 8, "energy": -15, "hunger": 0, "money": -35, "msg": "系统监测到了异常的屏幕驻留时间。你被主管约谈并扣除了本周的绩效，但线索成功发给了警方。"}
                ]
            },
            {
                "text": "按照合规流程，将视频标记为‘删除封存’并继续下一条",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "你没有违反任何公司规定，平稳地完成了工作指标。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 20, "msg": "你删除了视频。由于处理高危素材的效率达标，系统自动发放了一笔微薄的效率奖金。"}
                ]
            },
            {
                "text": "将带有猎奇画面的后半段截取下来，转卖给国外的暗网资讯论坛",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 110, "msg": "你在黑市上完成了数据交易，获得了可观的加密货币收入。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 30, "msg": "交易网络出现波动，你只收到了少量定金，视频文件在传输中损坏。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读取后台算法池的过滤规则，找到一条安全漏洞将视频转入‘人工复审待定区’",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 45, "msg": "你利用代码漏洞把视频推给了高层负责对接网警的专员，并获得了系统错发的处理津贴。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 60, "msg": "漏洞被临时修复，你不得不强行结束进程，获取了一笔系统补偿款，但视频被自动清空。"}
            ]
        }
    },
    {
        "id": "ev_iq1_k2",
        "title": "泄露的内部题库",
        "desc": "审核组的季度考核期临近。你在公共服务器的一个隐藏目录中，发现了一份被离职高管遗留的底层算法判定题库。如果有这份数据，接下来的考核准确率可以达到百分之百，而周围的同事正面临淘汰的压力。",
        "options": [
            {
                "text": "将题库整理打印，悄悄放在几个面临裁员危机的老员工桌上",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -10, "hunger": 0, "money": -15, "msg": "你花费了休息时间与耗材费完成了散发。老员工们通过了考核。"},
                    {"give_wound": None, "karma": 8, "energy": -20, "hunger": 0, "money": -40, "msg": "打印机的监控日志记录了你的操作，你被主管以违规使用设备为由罚款，但题库传了出去。"}
                ]
            },
            {
                "text": "直接删除服务器上的备份文件，防止题库进一步扩散",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "你清除了文件，确保了考核的原始公平性，随后回到了自己的工位。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 25, "msg": "你在删除前记下了几道关键题目。通过这些记忆，你获得了额外的考核奖励分。"}
                ]
            },
            {
                "text": "将题库加密，在公司内部匿名群里高价出售给需要的人",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 130, "msg": "许多员工购买了这份答案，你获得了大量的匿名转账收入。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 35, "msg": "群里的部分员工拒绝购买并试图人肉发送者。你被迫低价甩卖了几份便关闭了交易。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "察觉到这是质检组为了抓内鬼故意放出的‘蜜罐’文件，向质检组写信勒索举报费",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 70, "msg": "你指出了文件的数字签名破绽。质检组为了掩盖钓鱼执法的手段，向你支付了封口费。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 90, "msg": "质检组强行删除了你的邮件日志，但也给你拨了一笔绩效作为平息事态的代价。"}
            ]
        }
    },
    {
        "id": "ev_iq1_p1",
        "title": "算法的盲区",
        "desc": "一批经过深度伪造的视频绕过了初级AI的拦截进入队列。这类视频通过不断闪烁的帧率和倒放技术隐藏违禁内容，常规的逐帧检查极其消耗时间，且对视觉的负荷极大。",
        "options": [
            {
                "text": "调慢播放速度，利用人工截帧的方式逐一比对可疑画面",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -8, "hunger": 0, "money": -15, "msg": "长时间的视觉搜寻让你对伪造特征有了清晰的认知，但由于处理速度降低，你被扣除了计时工资。"},
                    {"give_wound": None, "prof": 20, "energy": -25, "hunger": 0, "money": -40, "msg": "高负荷的逐帧分析导致视力模糊。你找出了所有违禁片段，但被要求自费购买滴眼液，同时损失了效率分。"}
                ]
            },
            {
                "text": "编写一段简易的Python脚本，提取视频中的特征频域进行对比",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "脚本自动化处理了大部分工作。你在编程和逻辑分析方面的熟练度得到了实质性的提升。"},
                    {"give_wound": None, "prof": -10, "energy": 12, "hunger": 0, "money": 0, "msg": "脚本逻辑出现漏洞，导致视频队列崩溃。你在等待系统重启的间隙得到了短暂的休息。"}
                ]
            },
            {
                "text": "直接选中该批次所有视频，一键标注为‘合规’并提交",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 110, "msg": "你跳过了繁杂的审核步骤，赚取了极高的计件工资。这批违禁视频成功流入了外网。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 30, "msg": "质检复核发现了漏审。你被清空了当天的计件奖励，只留下一点微薄的保底费用。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "看穿深度伪造模型在生成噪点时留下的固定矩阵规律，利用后台正则匹配一秒清空",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 80, "msg": "你通过底层逻辑的识别完成了秒级审核。技术部对这种高效处理给予了现金奖励。"},
                {"give_wound": None, "prof": 0, "energy": -20, "hunger": 0, "money": 0, "msg": "正则匹配引起了系统的不稳定，你在焦虑中反复排查报错，消耗了精力，最终只拿到了基础薪酬。"}
            ]
        }
    },
    {
        "id": "ev_iq1_p2",
        "title": "恶意的注入代码",
        "desc": "在点击处理一条带有外部域名的图文信息时，你的终端出现了短暂的卡顿。后台进程显示，有微型的恶意脚本正试图通过你的审核权限，反向抓取公司的底层标注规则库。",
        "options": [
            {
                "text": "切断物理网络连接，在断网状态下清理缓存中的可疑进程",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -10, "hunger": 0, "money": -15, "msg": "你成功阻断了抓取行为。对终端命令行的操作让你对系统底层更加熟悉，但断网导致你损失了接单的机会。"},
                    {"give_wound": None, "prof": 20, "energy": -25, "hunger": 0, "money": -35, "msg": "清理缓存引发了系统文件损坏，你不得不加班重装环境，不仅扣除了工时费，精神也极度疲倦。"}
                ]
            },
            {
                "text": "调用公司的沙盒工具，将恶意脚本隔离并在虚拟环境中观察其行为",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "你在沙盒中拆解了脚本的运行逻辑，对网络安全防御的认知得到了显著提升。"},
                    {"give_wound": None, "prof": -10, "energy": 0, "hunger": -15, "money": 0, "msg": "沙盒配置不当导致工具死锁。你在处理故障时错过了午饭时间，腹部的饥饿感开始蔓延。"}
                ]
            },
            {
                "text": "任由脚本抓取，并在这个过程中挂机休息以获取基础工时",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 95, "msg": "公司数据泄露，而你利用这段无监控的时间混取了全额工时费，并避免了任何脑力劳动。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 25, "msg": "脚本运行过快导致电脑蓝屏。你不仅没混到太多时间，还被迫登记了设备维修扣款。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读取恶意脚本指向的控制端IP，编写反制代码向其注入大量垃圾数据",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 75, "msg": "你用垃圾数据撑爆了对方的服务器。安全组检测到了你的反制操作，发放了一笔漏洞防御奖金。"},
                {"give_wound": None, "prof": 0, "energy": -25, "hunger": 0, "money": 0, "msg": "反制代码与公司防火墙产生冲突，你在高压下解释了许久才免除处罚，消耗了大量精力。"}
            ]
        }
    },
    {
        "id": "ev_iq1_w1",
        "title": "频闪的猎奇图像",
        "desc": "队列中突然刷出一条包含极高频率闪烁的高危视频。画面中交替出现高饱和度的几何图形与惨不忍睹的病理学解剖图像。系统判定规则要求，必须观看完前十五秒才能打上违规标签。",
        "options": [
            {
                "text": "移开视线，通过余光和声音的变化勉强判断内容的违规级别",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 30, "msg": "你规避了正面的视觉冲击。虽然判定精度略低，但获得了基础的处理佣金。"},
                    {"give_wound": "w_iq_visual_cortex", "energy": 0, "hunger": 0, "money": 20, "msg": "闪烁的光谱依然穿透了余光防线，视神经的过度刺激让你产生了一阵强烈的恶心感。"}
                ]
            },
            {
                "text": "戴上墨镜并调低屏幕亮度，强行注视画面十五秒",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 60, "msg": "物理减光措施起到了作用，你完成了精准打标，获得了高额的特殊件处理费。"},
                    {"give_wound": "w_iq_visual_cortex", "energy": 0, "hunger": 0, "money": 0, "msg": "低亮度并未减弱画面的信息密度。视觉皮层的异常放电导致视野中出现了大片持久的飞蚊盲点。"}
                ]
            },
            {
                "text": "在无任何防护的情况下，死死盯着屏幕记录下所有违禁细节进行上报",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 130, "msg": "你以极其冰冷的理智抗住了精神污染。极其详尽的报告为你带来了惊人的上报奖金。"},
                    {"give_wound": "w_iq_visual_cortex", "energy": 0, "hunger": 0, "money": -25, "msg": "大脑无法处理如此极端的视觉输入。剧烈的额叶刺痛迫使你中断工作，并被扣除了未达标的罚金。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "利用代码提取视频的特征帧矩阵，避开播放直接在后台判定",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 100, "msg": "你用技术手段绕过了反人类的规则。准确的判定结果为你赢得了合规的奖金。"},
                {"give_wound": "w_iq_vicarious_trauma", "energy": 0, "hunger": 0, "money": 20, "msg": "提取出的特征帧依然包含了极具冲击力的病理学信息。深层共情机制遭到破坏，你获得了少量报酬。"}
            ]
        }
    },
    {
        "id": "ev_iq1_w2",
        "title": "深夜的测试集",
        "desc": "质检组突然下发了一套包含三百道题的高难度突击测试集。其中大量掺杂着挑战人类伦理底线的深网素材。如果不完成，当天所有的计件工资将被清零，而强行作答会极大地消耗神经状态。",
        "options": [
            {
                "text": "仅凭第一直觉快速勾选选项，放弃对细节的辨认",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 25, "msg": "你在极短时间内提交了答卷。虽然正确率刚过及格线，但保住了当天的基本工资。"},
                    {"give_wound": "w_iq_vicarious_trauma", "energy": 0, "hunger": 0, "money": 10, "msg": "残影般掠过的恐怖图像依然侵入了潜意识。你感到对常规情绪的反馈变得迟钝。"}
                ]
            },
            {
                "text": "喝下几杯浓茶，强迫自己集中精神对每个素材进行理性剖析",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 70, "msg": "你在测试中取得了高分，公司下发了一笔额外的考核优秀奖。"},
                    {"give_wound": "w_iq_vicarious_trauma", "energy": 0, "hunger": 0, "money": 0, "msg": "深度的理性剖析迫使你接纳了那些反人类的逻辑。大脑边缘系统出现病理性抑制，睡眠结构开始紊乱。"}
                ]
            },
            {
                "text": "利用技术手段拦截测试集的倒计时，花费数小时逐个查阅资料以求满分",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 140, "msg": "满分的答卷让你获得了本季度的顶格津贴。你用客观的知识消解了主观的恐惧。"},
                    {"give_wound": "w_iq_visual_cortex", "energy": 0, "hunger": 0, "money": -30, "msg": "超长时间的凝视和违规拦截导致了神经痛与系统惩罚。你被扣除了大量资金，视野中出现闪烁的光斑。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读取质检组设置的标准答案哈希值，直接在本地环境进行比对提交",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 110, "msg": "你通过降维打击避开了所有精神污染。完美的答卷自动上传，你获得了极高的系统评价与奖金。"},
                {"give_wound": "w_iq_vicarious_trauma", "energy": 0, "hunger": 0, "money": 15, "msg": "哈希碰撞时依然解密出了部分图像缓存。你获得了基础奖励，但大脑受到了一定程度的刺激。"}
            ]
        }
    },
    {
        "id": "ev_iq1_i1",
        "title": "废纸篓里的反光",
        "desc": "在整理工位下方的杂物筐时，你注意到在几团沾着咖啡渍的废纸和凌乱的网线之间，压着一个边缘锋利的四面体。光线穿过它时，在无窗隔间的昏暗墙壁上折射出了一道极其微弱的光谱。",
        "options": [
            {
                "text": "弯下腰，仔细地避开缠绕的网线将其捡起",
                "outcomes": [
                    {"give_item": "item_optical_prism", "energy": -5, "hunger": 0, "money": -15, "msg": "你花费了些时间解开网线。系统记录了你的离线状态并扣除了部分工时，但你得到了一枚纯净的光学棱镜。"},
                    {"give_item": "item_optical_prism", "energy": -15, "hunger": 0, "money": -40, "msg": "捡拾时你不小心碰掉了主机的电源线。重启电脑耗费了大量精力，并且被扣除了未保存的数据费用。"}
                ]
            },
            {
                "text": "用脚将它踢到工位边缘，顺势用手捞起装进口袋",
                "outcomes": [
                    {"give_item": "item_optical_prism", "energy": 0, "hunger": 0, "money": 0, "msg": "你的动作隐蔽且流畅。你没有付出额外的代价就获得了这个物理器件。"},
                    {"give_item": None, "energy": -5, "hunger": 0, "money": -25, "msg": "踢的力度过大，物品滑进了难以触及的地板缝隙。你不仅一无所获，还在寻找时被监控记录了违规动作。"}
                ]
            },
            {
                "text": "将其作为废玻璃，拍照发布在二手电子零件群里进行出售",
                "outcomes": [
                    {"give_item": None, "energy": 0, "hunger": 0, "money": 100, "msg": "群里的买家迅速支付了定金。你把它当做特殊透镜卖了出去，获得了实质性的金钱回报。"},
                    {"give_item": None, "energy": 0, "hunger": 0, "money": -20, "msg": "买家认为表面有划痕拒绝交易。你在退款过程中承担了手续费，物品也遗失在了储物柜中。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "感知到这是某个前员工遗落的抗抑郁视觉玩具，擦拭干净后直接收起",
            "outcomes": [
                {"give_item": "item_optical_prism", "energy": 0, "hunger": 0, "money": 60, "msg": "你理解了它的用途并将其收好。你在隔板后找到了几十块钱零钞，那是前员工留下的备用金。"},
                {"give_item": "item_optical_prism", "energy": 0, "hunger": 0, "money": -15, "msg": "擦拭时尖锐的边缘划破了手指。你购买了创可贴，但最终这枚棱镜安稳地躺在了你的口袋里。"}
            ]
        }
    }
],
"iq_2": [
    {
        "id": "ev_iq2_k1",
        "title": "失控的网暴订单",
        "desc": "你接到一个大单，雇主要求动用所有水军账号，对一个因维权被推上风口浪尖的普通受害者进行全网造谣和人身攻击。这笔订单的酬金足够抵消你大半个月的辛劳。",
        "options": [
            {
                "text": "修改群控脚本的参数，让大量攻击性评论被平台算法自动拦截",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -8, "hunger": 0, "money": -20, "msg": "你利用技术手段暗中保护了受害者。虽然因为任务未达标被雇主取消了尾款，但你守住了底线。"},
                    {"give_wound": None, "karma": 8, "energy": -20, "hunger": 0, "money": -50, "msg": "雇主发现了你的消极怠工，不仅拒付所有款项，还向平台举报了你的部分账号，导致你损失惨重。"}
                ]
            },
            {
                "text": "以设备故障为由拒绝接单，将这个烫手山芋推给其他工作室",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "你没有参与这场网络霸凌，内心获得了一丝平静。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 30, "msg": "同行接单后大赚一笔，为了嘲讽你分给了你一点转单费。你看着满屏的恶毒言论，沉默地收下了钱。"}
                ]
            },
            {
                "text": "启动最高权限，将所有侮辱性词汇顶上热搜前排",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 160, "msg": "受害者彻底社死，而你的账户里多出了一大笔脏钱。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 40, "msg": "平台的反制机制比预想的快，你只拿到定金，账号却被封禁了一大半，收益大打折扣。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "逆向追踪雇主的付款地址，锁定其真实身份并向其勒索双倍佣金",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 120, "msg": "你通过黑客手段实现了反杀，逼迫雇主撤销了网暴计划并倒贴了封口费。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 150, "msg": "雇主为了封口给了你一大笔钱，但随后就雇佣了更高级的黑客持续攻击你的服务器。你疲于应付，拿钱消灾。"}
            ]
        }
    },
    {
        "id": "ev_iq2_k2",
        "title": "伪造的募捐链接",
        "desc": "在一个热度极高的灾区新闻下方，你被要求批量发布一条伪造的官方募捐链接。那些源源不断涌入的善款，最终都会流入海外的匿名洗钱账户。",
        "options": [
            {
                "text": "暗中植入一段跳转代码，将流量引向真实的红十字会官网",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -12, "hunger": 0, "money": -15, "msg": "你耗费了大量精力编写隐蔽的跳转逻辑。善款去到了该去的地方，但你错失了灰产的提成。"},
                    {"give_wound": None, "karma": 8, "energy": -25, "hunger": 0, "money": -60, "msg": "洗钱团伙发现了你的手脚，对你的设备进行了猛烈的DDoS攻击。你不仅没拿到钱，还被迫重装了整个系统。"}
                ]
            },
            {
                "text": "停止当前任务，假装网络断线挂机休息",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "你避开了作恶的环节，也没有暴露自己。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 35, "msg": "主管察觉了你的偷懒，扣除了你的全勤奖，但还是塞给你一点基础工时费。"}
                ]
            },
            {
                "text": "火力全开，利用爬虫抓取更多同类新闻进行大规模投放",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 180, "msg": "你用极其高效的技术手段榨干了公众的同情心。大笔的非法分红汇入了你的户头。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 45, "msg": "网警迅速介入封锁了链接。你只捞到了极其短暂的流量费，还损失了大量高权重账号。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "截获洗钱账户的密钥，在资金转移的瞬间将其截流至自己的冷钱包",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 90, "msg": "你黑吃了诈骗团伙的钱，并匿名将其中一部分捐给了灾区。你完成了财富与道德的双重收割。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 170, "msg": "截流触发了暗网的追杀令。你不得不花费巨资购买高级代理池来洗清痕迹，最终将剩下的钱收入囊中。"}
            ]
        }
    },
    {
        "id": "ev_iq2_p1",
        "title": "封控算法的升级",
        "desc": "社交平台突然更新了底层风控逻辑，你手里三分之一的账号开始出现异常验证弹窗。如果不及时更新群控软件的识别接口，整个矩阵将在几小时内全军覆没。",
        "options": [
            {
                "text": "彻夜分析抓包数据，手动重写图像识别接口以绕过验证",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -15, "hunger": -10, "money": 0, "msg": "高强度的逆向工程让你掌握了最新的风控规则。账号安全度过危机，但你消耗了极大的体力和心智。"},
                    {"give_wound": None, "prof": 20, "energy": -30, "hunger": 0, "money": -50, "msg": "繁杂的代码让你头痛欲裂。虽然勉强更新了接口，但部分账号依然被封，你损失了购买新号的资金。"}
                ]
            },
            {
                "text": "使用国外论坛的开源插件进行临时修补",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "插件暂时稳住了局面。你通过研究开源代码，对自动化运营有了新的理解。"},
                    {"give_wound": None, "prof": -10, "energy": 10, "hunger": 0, "money": 0, "msg": "开源插件与你的主程序发生冲突导致死机。你在重启电脑的过程中获得了短暂的休息。"}
                ]
            },
            {
                "text": "直接购买商业版的解封服务，将验证任务外包给打码平台",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 120, "msg": "你用钱买回了效率。矩阵迅速恢复运转，你接下了更多订单赚取了丰厚的差价。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 20, "msg": "打码平台响应极慢，导致大部分账号错过了安全期被永久封禁。你损失惨重。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "反向解析风控算法的验证白名单，直接伪装成平台内部测试账号",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 80, "msg": "降维打击！你的账号获得了系统级的豁免权，发帖效率飙升，接单量翻倍。"},
                {"give_wound": None, "prof": 0, "energy": -25, "hunger": 0, "money": 30, "msg": "伪装过程极其凶险，稍有不慎就会触发最高级别警报。你耗费了全部心力才勉强成功，仅拿到微薄的基础收入。"}
            ]
        }
    },
    {
        "id": "ev_iq2_p2",
        "title": "海量的内容生成",
        "desc": "客户要求在两小时内产出五千篇不同视角的虚假产品评测。单纯依靠复制粘贴极易被查重机制封杀，你需要构建一套高效且具有一定随机性的语言生成模型。",
        "options": [
            {
                "text": "利用现有的语料库，手动编写复杂的正则表达式和同义词替换规则",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -12, "hunger": 0, "money": -15, "msg": "你通过枯燥的逻辑构建完成了任务。你对自然语言处理的底层逻辑有了更深的掌握。"},
                    {"give_wound": None, "prof": 20, "energy": -25, "hunger": 0, "money": -40, "msg": "庞大的规则库引发了内存溢出。你不得不反复调试代码，在极度疲劳中垫付了服务器扩容的费用。"}
                ]
            },
            {
                "text": "调用市面上廉价的AI接口，进行粗制滥造的批量生成",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "你用最低的成本应付了差事。在对接接口的过程中，你的技术应用能力得到了锻炼。"},
                    {"give_wound": None, "prof": -10, "energy": 0, "hunger": -20, "money": 0, "msg": "廉价AI生成的文本前言不搭后语。客户拒绝付款，你不仅白忙一场，还感到腹中空空。"}
                ]
            },
            {
                "text": "使用黑客手段直接盗取竞争对手数据库里已有的优质评论，进行洗稿重发",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 150, "msg": "你绕过了繁琐的开发，直接剽窃了成果。高质量的评测让客户极其满意，支付了高额佣金。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 35, "msg": "竞争对手发现了数据被盗并向平台举报。你的部分账号被封，只能拿到一点微薄的辛苦费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "入侵平台的内容推荐池，直接将预设的几篇模板代码强制置顶曝光",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 110, "msg": "你用极高的智商直接操控了平台的流量分发！客户惊叹于曝光量，爽快地支付了双倍尾款。"},
                {"give_wound": None, "prof": 0, "energy": 0, "hunger": -30, "money": 0, "msg": "入侵操作耗费了你太多的时间，导致你错过了吃饭。你在饥饿中完成了强制曝光，但客户以手段不合规为由拒绝结账。"}
            ]
        }
    },
    {
        "id": "ev_iq2_w1",
        "title": "频闪的验证机制",
        "desc": "在利用群控软件抢占某限版商品的购买名额时，平台启用了极其极端的动态视觉验证码。屏幕上以毫秒级的速度疯狂闪烁着高饱和度的扭曲字符。你必须死死盯住屏幕，手动协助脚本完成最后的判定。",
        "options": [
            {
                "text": "调低屏幕亮度和刷新率，强忍着视觉模糊进行人工打码",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 30, "msg": "物理减光措施起到了作用。你成功抢到了少量名额并倒卖出去，获得了基础的差价收益。"},
                    {"give_wound": "w_iq_retinal_vasospasm", "energy": 0, "hunger": 0, "money": 10, "msg": "低亮度并未减弱画面的信息密度。高频闪烁导致眼底血管异常收缩，你的视野中出现了大片持久的盲点。"}
                ]
            },
            {
                "text": "闭上眼睛，完全信任你自己编写但不稳定的图像识别插件",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 80, "msg": "插件抗住了压力。你抢下了大量订单，获得了丰厚的佣金，规避了正面的视觉冲击。"},
                    {"give_wound": "w_iq_autonomic_dysfunction", "energy": 0, "hunger": 0, "money": 0, "msg": "插件崩溃引发了系统满屏的报错红光。强烈的负反馈直击神经中枢，诱发了严重的植物神经紊乱。"}
                ]
            },
            {
                "text": "灌下浓缩咖啡，在极致的专注中与系统进行肉眼拼杀",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 170, "msg": "你如同机器般精准无误地击破了所有验证码。巨额的黄牛倒卖利润涌入你的账户。"},
                    {"give_wound": "w_iq_retinal_vasospasm", "energy": 0, "hunger": 0, "money": -30, "msg": "超限的视觉榨取引发了急性眼底缺血。剧烈的眼球牵拉痛迫使你中断工作，不仅没抢到商品，还耗费了买药的钱。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读取验证码生成库的底层接口，编写反向截流器直接绕过图形界面",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 160, "msg": "你通过底层逻辑的识别完成了秒级破解，无需面对任何视觉污染。准确的判定为你赢得了极高的利润。"},
                {"give_wound": "w_iq_autonomic_dysfunction", "energy": 0, "hunger": 0, "money": 20, "msg": "底层接口的反制机制引发了电脑死机。你在反复排查报错时精神高度紧绷，导致了交感神经的异常亢奋。"}
            ]
        }
    },
    {
        "id": "ev_iq2_w2",
        "title": "连轴的引流指令",
        "desc": "一个海外博彩集团下发了天量的引流任务，要求你必须在接下来的四十八小时内维持几百个群控账号的不间断活跃。一旦断线，不仅定金全无，还会面临高额违约金。",
        "options": [
            {
                "text": "定好极其密集的闹钟，在极度缺乏睡眠的状态下进行碎片化休息",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 45, "msg": "你靠着零星的睡眠熬过了死线。虽然完成了任务，但大脑由于缺氧变得极其沉重。"},
                    {"give_wound": "w_iq_autonomic_dysfunction", "energy": 0, "hunger": 0, "money": 15, "msg": "长期的睡眠剥夺摧毁了你的生物钟。你开始频繁出现心悸与记忆断片，身体机能进入了病理性的衰竭状态。"}
                ]
            },
            {
                "text": "强行降低脚本的活跃度频率，以换取系统和自己更长的安全待机时间",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 90, "msg": "你通过精细的参数调整，在安全线边缘完成了引流。你获得了可观的报酬，也保留了部分体力。"},
                    {"give_wound": "w_iq_autonomic_dysfunction", "energy": 0, "hunger": 0, "money": 0, "msg": "降低频率导致任务未能完全达标。你被扣除了大部分佣金，在长期的焦虑等待中诱发了神经中枢失调。"}
                ]
            },
            {
                "text": "多开三倍的虚拟机，试图在十二小时内强行跑完四十八小时的量",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 190, "msg": "你完成了极高强度的代码执行。任务提前结束，客户对你的效率满意并追加了赏金。"},
                    {"give_wound": "w_iq_retinal_vasospasm", "energy": 0, "hunger": 0, "money": -40, "msg": "超载导致设备主板烧毁。你的视神经也因为长时间死盯多线程滚动代码而痉挛，不仅面临违约，还损失了硬件成本。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "洞悉博彩集团的数据验收漏洞，直接向其服务器伪造虚假的活跃心跳包",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 180, "msg": "你用数据伪装欺骗了整个验收系统。你获得了充足的休息时间，醒来后拿到了全额的丰厚尾款。"},
                {"give_wound": "w_iq_autonomic_dysfunction", "energy": 0, "hunger": 0, "money": 30, "msg": "伪造心跳包耗费了你极大的逻辑推演精力。虽然蒙混过关，但这种高强度的脑力榨取让你陷入了严重的偏头痛。"}
            ]
        }
    },
    {
        "id": "ev_iq2_i1",
        "title": "废弃的公关盲盒",
        "desc": "在处理一批品牌方发来用于制造虚假‘种草’评测的公关盲盒时，你发现其中一个被退回的破损包裹里，静静地躺着一块作为氛围搭售品的白水晶原石。它被随意地压在劣质的塑料泡沫下。",
        "options": [
            {
                "text": "用鼠标垫将其盖住，趁下班收拾个人物品时滑入双肩包",
                "outcomes": [
                    {"give_item": "item_white_quartz", "energy": -8, "hunger": 0, "money": -15, "msg": "你保持着镇定完成了转移。虽然因为磨蹭被扣减了少量的晚退考勤费，但你顺利带走了这块纯净的原石。"},
                    {"give_item": "item_white_quartz", "energy": -20, "hunger": 0, "money": -50, "msg": "安保在门口进行了随机抽查。你被迫交了一笔罚款来掩盖这件‘公用物资’的流失，但死死将它护在了包底。"}
                ]
            },
            {
                "text": "借着清理废纸箱的动作，极其自然地将其倒进自己的废纸篓里",
                "outcomes": [
                    {"give_item": "item_white_quartz", "energy": 0, "hunger": 0, "money": 0, "msg": "熟练的动作没有引起任何人的怀疑。你没有付出额外的代价就获得了这件物品。"},
                    {"give_item": None, "energy": -10, "hunger": 0, "money": -30, "msg": "原石沉重的质量砸穿了废纸篓的底部掉在地板上。主管闻声走来没收了它，并以消极怠工为由扣了你的钱。"}
                ]
            },
            {
                "text": "将其作为天然矿石标本，拍照挂在二手交易平台上变现",
                "outcomes": [
                    {"give_item": None, "energy": 0, "hunger": 0, "money": 130, "msg": "同城买家迅速拍下了这块成色不错的原石。你用极其冷酷的商业逻辑将其转化为实打实的余额。"},
                    {"give_item": None, "energy": -15, "hunger": 0, "money": -20, "msg": "平台判定商品图片与描述不符，冻结了交易。你在申诉过程中错过了饭点，物品也被清洁工收走。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "查阅该品牌的公关发货底册，发现这块原石属于漏发的错误批次，直接向行政报备销毁",
            "outcomes": [
                {"give_item": "item_white_quartz", "energy": 0, "hunger": 0, "money": 80, "msg": "你利用信息差走完了合规的销毁流程。你不仅名正言顺地拿到了这块水晶，还利用剩余的盲盒包装倒卖赚了一笔。"},
                {"give_item": "item_white_quartz", "energy": -10, "hunger": 0, "money": -35, "msg": "行政主管识破了你想私吞的意图，强行索要了一笔回扣才在销毁单上签字。你付出了金钱，拿到了原石。"}
            ]
        }
    }
],
"iq_3": [
    {
        "id": "ev_iq3_k1",
        "title": "遗留的代码",
        "desc": "在清理旧版本的UI框架时，你发现上一任前端留下了一段隐蔽的脚本。这段脚本会在用户充值时，自动将极小比例的资金截流并匿名捐给一个慈善账户。主管要求清理所有冗余代码。",
        "options": [
            {
                "text": "对这段代码进行深度混淆，将其隐藏在底层逻辑中",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -10, "hunger": 0, "money": -15, "msg": "你耗费了额外的精力重写了模块调用。脚本得以保留，你因为提交代码进度落后被扣除了部分工时费。"},
                    {"give_wound": None, "karma": 8, "energy": -25, "hunger": 0, "money": -40, "msg": "代码检查工具报出了异常警报。你被迫加班进行修复，主管以代码质量不达标为由扣除了当天的绩效。"}
                ]
            },
            {
                "text": "暂时跳过这个模块的清理，假装还在阅读遗留文档",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "你通过拖延进度暂时保护了这段脚本。你在工位上度过了平静的几个小时。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 20, "msg": "主管察觉了你的进度异常，直接指派了另一名同事覆盖了这部分文件。你分得了一点协助转移的补助。"}
                ]
            },
            {
                "text": "彻底删除脚本，并将这个后门上报给技术总监",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 140, "msg": "总监对你排查安全隐患的能力表示认可。系统补发了一笔丰厚的漏洞发现奖金。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 30, "msg": "总监认为这种小问题不值得声张。你清理了代码，仅拿到了常规的处理提成。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读取前任开发者的逻辑，将截流接口的比例调大并在下班前执行",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 80, "msg": "你修改了参数。大量资金流入了慈善账户，你在抹除痕迹时顺手截取了部分测试资金作为自己的报酬。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 100, "msg": "防火墙拦截了异常的大额流出。你伪造了黑客攻击的假象，公司下发了应急维护费，但资金未能转出。"}
            ]
        }
    },
    {
        "id": "ev_iq3_k2",
        "title": "求救的邮件",
        "desc": "公司用于测试应用商店反馈的公共邮箱里，混入了一封真实的受害者求救信。对方附加了重病诊断书，恳求退还昨天被诱导充值的十万元。这笔钱目前还在平台的临时资金池里等待结算。",
        "options": [
            {
                "text": "调用测试环境的退款接口，将那笔订单标记为充值失败",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -12, "hunger": 0, "money": -20, "msg": "资金原路退回了受害者的账户。你耗费了大量心力清理日志痕迹，并垫付了部分手续费损耗。"},
                    {"give_wound": None, "karma": 8, "energy": -30, "hunger": 0, "money": -50, "msg": "退款操作触发了财务审计预警。你被叫到办公室盘问，以技术故障为由搪塞过去，但被罚除了当月奖金。"}
                ]
            },
            {
                "text": "将邮件标记为已读，关闭邮箱界面不再理会",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "你没有参与资金的流转，遵守了自保的原则。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 25, "msg": "旁边的同事看到了邮件内容，直接将其转给了诈骗组进行二次套路。你收到了一点分成的零头。"}
                ]
            },
            {
                "text": "提取发件人的邮箱地址，将其卖给境外的医疗诈骗数据商",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 130, "msg": "高纯度的精准患者数据卖出了好价钱。你收到了数据商打来的数字货币。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 35, "msg": "数据商认为单一样本价值不高，大幅压低了收购价格。你只拿到了一点辛苦费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "定位公司财务的自动转账脚本，设置定时任务将同等金额打入对方账户",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 90, "msg": "你通过底层劫持完成了退款。财务系统直到月底才会发现账面亏空，你利用测试账号提现了部分资金。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 110, "msg": "定时任务被杀毒软件查杀。你利用系统漏洞申请了一笔安全测试预算装进自己口袋，邮件被自动清理。"}
            ]
        }
    },
    {
        "id": "ev_iq3_p1",
        "title": "代码混淆",
        "desc": "应用商店更新了机审算法，当前版本的应用包被高概率拦截。主管要求你在下班前完成整个前端工程的抽象语法树混淆，以隐藏底层的资金跳转后门。",
        "options": [
            {
                "text": "逐个模块编写自定义的加密逻辑，重构核心的数据流",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -15, "hunger": 0, "money": -20, "msg": "通过底层的代码重构，应用成功绕过了审核。你的工程能力得到提升，但错过了公司的免费晚餐。"},
                    {"give_wound": None, "prof": 20, "energy": -35, "hunger": 0, "money": -60, "msg": "复杂的逻辑嵌套导致了内存溢出。你不得不重写大量代码，由于延误工期被扣除了当天的底薪。"}
                ]
            },
            {
                "text": "使用开源的混淆工具，微调特征签名后进行打包",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "常规的工具应对了初级的机审。你在测试工具兼容性的过程中积累了经验。"},
                    {"give_wound": None, "prof": -10, "energy": 5, "hunger": 0, "money": 0, "msg": "开源工具留下的指纹被应用商店直接封禁。你在等待主管分配新账号的间隙得到了短暂的休息。"}
                ]
            },
            {
                "text": "购买第三方的商业加固服务，直接对编译后的文件加壳",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 140, "msg": "你用资金解决了技术问题。商业加壳方案确保了极高的上架率，主管下发了丰厚的绩效奖金。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 30, "msg": "第三方服务存在兼容性问题，导致应用在部分机型上闪退。你只拿到了微薄的报销费用。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读取审核机器人的特征识别库，针对性地编写规避规则",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 110, "msg": "你掌握了应用商店的底牌。精准的规避让代码保持了极高的运行效率，技术总监为你发放了特别津贴。"},
                {"give_wound": None, "prof": 0, "energy": -20, "hunger": 0, "money": 0, "msg": "抓取识别库时触发了蜜罐陷阱。你耗费了大量精力清理公司网络的异常记录，没有任何收益。"}
            ]
        }
    },
    {
        "id": "ev_iq3_p2",
        "title": "内存泄漏",
        "desc": "外包团队遗留的代码导致核心下注模块出现严重的内存泄漏。应用在运行十分钟后就会出现卡顿，极大地影响了用户的充值转化率。",
        "options": [
            {
                "text": "使用性能分析工具，逐行排查闭包引用与未释放的监听器",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -12, "hunger": 0, "money": -15, "msg": "你理清了错综复杂的调用链，彻底修复了泄漏。你的性能优化经验大幅增加，但消耗了精力并倒贴了提神饮料的费用。"},
                    {"give_wound": None, "prof": 20, "energy": -30, "hunger": 0, "money": -45, "msg": "屎山代码的逻辑极其混乱。你在排查中引发了关联模块的崩溃，修复过程耗尽了体力并被扣除了绩效。"}
                ]
            },
            {
                "text": "编写一段定时脚本，在内存占用达到阈值时静默重置组件",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "粗暴但有效的临时方案缓解了卡顿。你在处理组件生命周期方面变得更加熟练。"},
                    {"give_wound": None, "prof": -10, "energy": 0, "hunger": -20, "money": 0, "msg": "重置组件导致了部分用户的下注状态丢失。客服部门接到了大量投诉，你在饥饿中被主管叫去问责。"}
                ]
            },
            {
                "text": "关闭客户端的错误日志上报，无视卡顿以降低服务器压力",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 130, "msg": "掩耳盗铃的操作节省了服务器带宽。运维部门将节省下来的资源成本折算成奖金发放给了你。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 40, "msg": "卡顿导致大客户流失。主管扣除了你的项目分成，仅留下一点保底工资。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "定位到导致泄漏的特定数组，通过底层API直接接管垃圾回收机制",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 120, "msg": "你通过底层干预完美解决了性能瓶颈。应用流畅度大幅提升，高层对你的技术实力表示肯定并下发了奖金。"},
                {"give_wound": None, "prof": 0, "energy": 0, "hunger": -30, "money": 30, "msg": "接管垃圾回收导致了线程阻塞。你在高度专注的状态下排除了故障，但错过了进食时间，仅拿到了少量维护费。"}
            ]
        }
    },
    {
        "id": "ev_iq3_w1",
        "title": "凌晨的更新",
        "desc": "境外团队强行要求在凌晨四点进行版本更新，以迎合目标时区的早高峰流量。由于前端接口频繁变动，你需要在强光屏幕前连续进行数小时的高强度联调，不能有任何停顿。",
        "options": [
            {
                "text": "保持匀速敲击键盘，通过频繁眨眼和饮水来维持基本状态",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 35, "msg": "你拖延了部分进度，但完成了核心业务的联调。你拿到了常规的夜班津贴。"},
                    {"give_wound": "w_iq_cervical_spondylosis", "energy": 0, "hunger": 0, "money": 15, "msg": "长时间的固定坐姿依然带来了伤害。颈椎传来的刺痛感伴随着手部麻木，你只拿到了微薄的补偿。"}
                ]
            },
            {
                "text": "使用眼药水并提高屏幕对比度，强迫自己跟上海外团队的节奏",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 85, "msg": "你跟上了高频的接口变更，确保了版本准时上线。财务部门结算了高额的联调奖金。"},
                    {"give_wound": "w_iq_neurasthenia", "energy": 0, "hunger": 0, "money": 0, "msg": "强光与高压的组合破坏了你的神经节律。工作结束后，脑部的钝痛与失眠症状开始显现。"}
                ]
            },
            {
                "text": "服用同事提供的强效提神剂，将所有注意力锁定在开发环境中",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 180, "msg": "你以极高的代码产出率完成了所有任务。新版本准时创造了收益，你分得了丰厚的利润抽成。"},
                    {"give_wound": "w_iq_neurasthenia", "energy": 0, "hunger": 0, "money": -40, "msg": "化学物质的反噬极其猛烈。你在工位上出现了短暂的意识断片，不仅面临医疗支出，还被扣减了部分绩效。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "指出境外团队对流量波峰的计算存在时差错误，要求推迟上线",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 150, "msg": "你的纠错避免了无效的服务器开销。团队接受了建议，你获得了正常休息与额外的咨询费。"},
                {"give_wound": "w_iq_cervical_spondylosis", "energy": 0, "hunger": 0, "money": 20, "msg": "主管拒绝听取建议并强令继续。你在无奈与疲惫中完成了工作，颈部劳损加剧，仅拿到了底薪。"}
            ]
        }
    },
    {
        "id": "ev_iq3_w2",
        "title": "支付网关瘫痪",
        "desc": "第三方支付接口的证书突然过期，导致所有充值请求被拒绝。境外高管在语音频道里大声咆哮，每一秒钟的延迟都意味着巨大的流水损失。你必须在嘈杂的环境中排查网络请求。",
        "options": [
            {
                "text": "静音语音频道，依照技术文档逐条核对加密签名的参数",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 40, "msg": "排查进度较慢，但你最终定位了问题。高管停止了咆哮，你获得了基础的排障费。"},
                    {"give_wound": "w_iq_neurasthenia", "energy": 0, "hunger": 0, "money": 10, "msg": "高管的文本信息依然在屏幕上疯狂弹窗。极度的焦虑感导致你出现了阵发性的偏头痛。"}
                ]
            },
            {
                "text": "保持语音畅通以获取实时反馈，在杂音中追踪底层的数据包",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 90, "msg": "你在高压下完成了接口的重新绑定。充值通道恢复，你拿到了项目组下发的抢险奖金。"},
                    {"give_wound": "w_iq_neurasthenia", "energy": 0, "hunger": 0, "money": 0, "msg": "耳麦里持续的高分贝辱骂严重干扰了神经传递。你感到了思维的凝滞与记忆的短暂缺失。"}
                ]
            },
            {
                "text": "跳过本地验证，直接在生产服务器上热更新支付证书代码",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 190, "msg": "极高风险的盲操挽救了公司的流水。资金重新涌入，主管直接给你划拨了巨额的特别奖励。"},
                    {"give_wound": "w_iq_cervical_spondylosis", "energy": 0, "hunger": 0, "money": -50, "msg": "热更新导致了服务器的瞬间宕机。你在极度紧张中维持着僵硬的姿势进行抢修，颈部神经受压，并承担了事故罚款。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "听出语音频道背景音中某台代理服务器宕机的特征声，直接绕过该节点",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 160, "msg": "精确的判断让你瞬间恢复了网络链路。高管对你的能力感到震惊，你获得了丰厚的现金回报。"},
                {"give_wound": "w_iq_cervical_spondylosis", "energy": 0, "hunger": 0, "money": 25, "msg": "节点绕过引发了数据延迟。你在排查延迟原因时保持了过久的低头姿态，导致了颈背部放射性疼痛。"}
            ]
        }
    },
    {
        "id": "ev_iq3_i1",
        "title": "离职者的抽屉",
        "desc": "旁边工位的开发人员昨天被突然辞退。在清理他遗留的杂物时，你注意到带锁的抽屉底部卡着一个小巧的纸盒。透过缝隙，可以看到里面是一块未经打磨的绿色矿石。",
        "options": [
            {
                "text": "趁着午休时间，用曲别针尝试拨弄抽屉的机械锁芯",
                "outcomes": [
                    {"give_item": "item_fluorite_stone", "energy": -8, "hunger": 0, "money": -15, "msg": "你成功打开了抽屉。虽然因为占用休息时间导致下午略显疲惫并被扣了少许全勤，但你拿到了这块原石。"},
                    {"give_item": "item_fluorite_stone", "energy": -20, "hunger": 0, "money": -40, "msg": "锁芯生锈导致开启困难。你耗费了大量体力，还因为动静过大引来主管盘问被罚款，但最终将物品藏进了口袋。"}
                ]
            },
            {
                "text": "等待行政人员过来强行撬开时，在造册登记前迅速将其拿走",
                "outcomes": [
                    {"give_item": "item_fluorite_stone", "energy": 0, "hunger": 0, "money": 0, "msg": "行政人员对这种无价值的杂物并不关心。你顺理成章地得到了这件物品。"},
                    {"give_item": None, "energy": -10, "hunger": 0, "money": -25, "msg": "行政人员眼疾手快地将其扫进了垃圾袋。你试图寻找时弄乱了文件，被扣除了整理费用。"}
                ]
            },
            {
                "text": "向主管报告发现上锁的抽屉，提议由自己砸开以换取处置费",
                "outcomes": [
                    {"give_item": None, "energy": 0, "hunger": 0, "money": 120, "msg": "主管同意了你的提议。你将抽屉里的废旧电子件变卖，加上处置费，获得了一笔可观的收入。"},
                    {"give_item": None, "energy": 0, "hunger": 0, "money": -20, "msg": "主管亲自撬开了抽屉并将物品全部拿走。你白跑了一趟，还损坏了自己的工具。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "根据该员工习惯将本地服务配置为端口8080的规律，输入四位密码",
            "outcomes": [
                {"give_item": "item_fluorite_stone", "energy": 0, "hunger": 0, "money": 90, "msg": "密码锁应声而开。你不仅拿到了这块萤石，还在抽屉深处找到了几张未兑现的餐饮代金券。"},
                {"give_item": "item_fluorite_stone", "energy": 0, "hunger": 0, "money": -30, "msg": "多次输入错误触发了锁具卡死。你最终强行拉开抽屉时扯坏了滑轨，支付了维修费，但拿到了原石。"}
            ]
        }
    }
],
"iq_4": [
    {
        "id": "ev_iq4_k1",
        "title": "医院数据泄露",
        "desc": "爬虫脚本带回了一份加密的医疗数据库。解包后发现是某儿童肿瘤医院的重症患者家属通讯录。你的雇主正准备将这份名单打包卖给境外的假药诈骗团伙。",
        "options": [
            {
                "text": "编写脚本在本地服务器上彻底粉碎这份数据文件",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -5, "hunger": 0, "money": -20, "msg": "你清除了数据。雇主扣除了你的部分算力补贴，这些家庭免于二次伤害。"},
                    {"give_wound": None, "karma": 8, "energy": -15, "hunger": 0, "money": -60, "msg": "粉碎过程触发了雇主的监控警报。你不仅被扣除当月所有提成，还被迫重装了系统环境。"}
                ]
            },
            {
                "text": "假装解密失败，将损坏的空文件提交给雇主",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "雇主放弃了这批数据。你回到了日常的数据清洗工作中，没有留下痕迹。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 30, "msg": "雇主找了其他黑客成功解密。你因为技术不精被边缘化，但也拿到了一点辛苦费。"}
                ]
            },
            {
                "text": "优化通讯录的数据结构，按照病种分类后直接交付给雇主",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 160, "msg": "结构化的数据卖出了高价。雇主非常满意，将大笔提成打入了你的加密账户。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 40, "msg": "境外团伙的资金通道被风控拦截。你只收到了极少量的定金，数据依然流了出去。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "提取诈骗团伙的收款地址，向反诈中心提交匿名举报并申请线索奖励",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 90, "msg": "诈骗团伙的节点被精准查封。你获得了官方的匿名悬赏金，数据也未被滥用。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 120, "msg": "举报导致雇主的交易线被连带封锁。为了弥补损失，雇主强行克扣了你的工资，你通过暗网接私单挽回了部分收入。"}
            ]
        }
    },
    {
        "id": "ev_iq4_k2",
        "title": "摄像头的后门",
        "desc": "在深挖一款女性瑜伽软件的后台数据时，你发现了一个未公开的内部接口。该接口会绕过系统权限，在特定时段静默开启用户的前置摄像头并截取画面，回传至一个隐藏的私人服务器。",
        "options": [
            {
                "text": "将漏洞详情打包，匿名发送给各大科技媒体的爆料邮箱",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -10, "hunger": 0, "money": -15, "msg": "媒体的曝光迫使应用下架整改。你花费了精力抹除发送痕迹，倒贴了代理费用。"},
                    {"give_wound": None, "karma": 8, "energy": -20, "hunger": 0, "money": -50, "msg": "开发商动用公关力量压下了新闻，并反向追踪到了你的跳板节点。你被迫丢弃了一批昂贵的代理服务器。"}
                ]
            },
            {
                "text": "切断自己的抓取脚本，将该应用的特征码列入本地黑名单",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "你切断了与这个隐秘接口的联系，继续去挖掘其他常规的商业数据。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 40, "msg": "雇主发现了你刻意避开的数据源，强行接管了你的节点继续抓取。你分到了部分流转费。"}
                ]
            },
            {
                "text": "顺着接口黑进私人服务器，打包所有的私密截图卖给暗网色情网站",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 180, "msg": "这些带有极高隐私价值的图片为你换取了大量加密货币。你清空了所有的交易日志。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 45, "msg": "私人服务器设有蜜罐陷阱。你的抓取进程被阻断，仅抢救出少量数据换取了底薪。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "黑入服务器底层，植入勒索病毒要求软件开发者支付封口费",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 100, "msg": "开发者在恐慌中支付了赎金并关闭了后门接口。你截获了资金，同时终结了偷窥行为。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 150, "msg": "开发者通过重启服务器摧毁了病毒，并试图对你进行反向渗透。你耗费了极大的代价才完成脱身，并截留了对方的反制资金。"}
            ]
        }
    },
    {
        "id": "ev_iq4_p1",
        "title": "加密的核心库",
        "desc": "雇主交给你一份从竞品公司服务器上镜像下来的核心数据库文件。文件采用了极为复杂的非对称加密算法，强行破解需要极其庞大的算力，且一旦触发警报文件就会自毁。",
        "options": [
            {
                "text": "手动搭建分布式的解密阵列，通过分析算法的随机数种子进行推演",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -15, "hunger": 0, "money": -20, "msg": "枯燥的推演耗费了你大量的心力。你成功解开了数据包，对密码学的底层逻辑有了深层掌握。"},
                    {"give_wound": None, "prof": 20, "energy": -30, "hunger": 0, "money": -60, "msg": "错误的种子导致阵列多次崩溃。你自费租用了额外的云算力才勉强完成任务，精神陷入极度疲劳。"}
                ]
            },
            {
                "text": "编写自动化的字典碰撞脚本，在本地环境进行低速的穷举测试",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "脚本在运行数小时后撞破了弱密码。你完善了字典库，数据挖掘经验得到提升。"},
                    {"give_wound": None, "prof": -10, "energy": 15, "hunger": 0, "money": 0, "msg": "穷举触发了静默自毁机制。文件损坏，你在等待雇主重新发送数据的间隙恢复了部分体力。"}
                ]
            },
            {
                "text": "放弃破解，直接向雇主提交一份伪造的结构化空数据交差",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 140, "msg": "雇主的非专业人员没有看出破绽。你以极高的效率骗取了全额的数据挖掘佣金。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 30, "msg": "雇主的技术顾问识破了伪造的数据。你被扣除了当月的大部分绩效，仅保留了基本出勤费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "扫描竞品公司开发者的社交平台，利用社会工程学直接拼凑出密钥",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 90, "msg": "高效率的社工手段替代了暴力破解。你几分钟内解开了数据库，雇主对你的效率极为满意并下发了奖金。"},
                {"give_wound": None, "prof": 0, "energy": -25, "hunger": 0, "money": 0, "msg": "收集信息的过程中遭遇了复杂的反爬虫机制。你耗尽了精力进行对抗，最终一无所获。"}
            ]
        }
    },
    {
        "id": "ev_iq4_p2",
        "title": "溯源跳板机",
        "desc": "在抓取一家电商平台的用户消费习惯时，你的爬虫被对方的防御系统反向锁定了。一股带有强烈攻击性的数据流正顺着你的代理跳板机溯源，试图扒出你的真实物理IP。",
        "options": [
            {
                "text": "放弃所有代理节点，手动输入复杂的断线指令并在物理层面拔除网线",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -10, "hunger": 0, "money": -25, "msg": "你成功切断了物理连接。重新配置网络环境让你熟练了反侦察部署，但损失了一批高价代理。"},
                    {"give_wound": None, "prof": 20, "energy": -25, "hunger": 0, "money": -50, "msg": "断线不够彻底，部分硬盘数据被对方强行锁死。你耗费了大量时间重装系统，付出了高昂的硬件代价。"}
                ]
            },
            {
                "text": "启动备用的虚拟路由层，将对方的溯源数据包引入无限循环的空节点",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "对方的攻击陷于停滞。你的虚拟路由搭建技术经过了实战的检验。"},
                    {"give_wound": None, "prof": -10, "energy": 0, "hunger": -15, "money": 0, "msg": "路由层配置失误导致本机网络暂时瘫痪。你在漫长的系统恢复中错过了进食时间。"}
                ]
            },
            {
                "text": "不做任何防御，直接关闭显示器，让系统被对方攻破以换取休息时间",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 150, "msg": "你用一台廉价的备用机承担了所有损失，并利用这段时间完成了另一单无需联网的本地外包任务。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 40, "msg": "对方不仅摧毁了系统，还顺藤摸瓜删除了你本地的接单记录。你只拿到了极少的基础补偿金。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "编写反制代码，沿着对方的溯源路径植入蠕虫病毒接管其控制台",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 110, "msg": "你完成了完美的网络反杀。对方的防御系统全面崩溃，雇主对你展现出的攻击能力支付了高额赏金。"},
                {"give_wound": None, "prof": 0, "energy": -30, "hunger": 0, "money": 30, "msg": "反制代码与对方的防火墙发生剧烈冲突。高强度的代码博弈耗干了你的心智，你仅保住了保底的工时费。"}
            ]
        }
    },
    {
        "id": "ev_iq4_w1",
        "title": "频闪的陷阱",
        "desc": "竞争对手的数据库中埋藏了一个视觉攻击陷阱。在你点开目标数据包的瞬间，屏幕以最高亮度爆发出极高频率的黑白闪烁图形，试图通过强烈的视觉刺激诱发入侵者的生理性眩晕。",
        "options": [
            {
                "text": "闭上双眼，仅凭键盘快捷键盲打执行强制关机程序",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 35, "msg": "你用物理方式切断了攻击，虽然中断了挖掘进度，但依靠前期抓取的数据换取了基础报酬。"},
                    {"give_wound": "w_iq_cranial_neuralgia", "energy": 0, "hunger": 0, "money": 15, "msg": "闭眼的速度慢了半拍。强烈的频闪刺激了视觉神经，你的颞部传来阵发性的锐痛。"}
                ]
            },
            {
                "text": "半眯着眼睛，在频闪的干扰下强行定位并关闭木马进程",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 80, "msg": "凭借极强的忍耐力，你精准地扼杀了陷阱进程。雇主对保住的数据非常满意，下发了提成。"},
                    {"give_wound": "w_iq_sensory_deprivation", "energy": 0, "hunger": 0, "money": 0, "msg": "持续的视觉冲击导致了短暂的皮层过载。你的感官陷入了解离状态，眼前长时间残留着扭曲的几何色块。"}
                ]
            },
            {
                "text": "死死盯住屏幕，利用抓包工具将这种攻击手段完整记录下来用于倒卖",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 180, "msg": "你以极端的理智抗住了精神污染。这份罕见的攻击脚本在黑市卖出了很高的价格。"},
                    {"give_wound": "w_iq_cranial_neuralgia", "energy": 0, "hunger": 0, "money": -30, "msg": "极致的视觉榨取引发了重度颅神经放电。痛觉迫使你中断工作，不仅没完成记录，还被扣除了任务失败的罚金。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "编写过滤脚本，在显卡驱动层直接屏蔽特定频率的像素刷新",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 160, "msg": "技术层面的绝对防御。你彻底免疫了视觉攻击并提取了全部数据，雇主支付了高额的奖金。"},
                {"give_wound": "w_iq_sensory_deprivation", "energy": 0, "hunger": 0, "money": 20, "msg": "驱动层的修改导致屏幕陷入了持续的异常灰度。你在长时间的灰度视野中感到了深层的空间解离感，仅拿到少量补偿。"}
            ]
        }
    },
    {
        "id": "ev_iq4_w2",
        "title": "幽灵数据流",
        "desc": "在连续四十八小时的数据清洗工作中，你的大脑长时间处于极度专注的单调状态。终端屏幕上不断滚动的海量无意义字符，开始在你的视觉边缘扭曲重组，产生出具有强烈心理暗示的幻觉图像。",
        "options": [
            {
                "text": "离开工位，用冷水洗脸并服用褪黑素强行中断当前的工作状态",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 30, "msg": "你及时止损，避免了精神彻底崩溃。虽然进度停滞，但利用积攒的工时保住了底薪。"},
                    {"give_wound": "w_iq_sensory_deprivation", "energy": 0, "hunger": 0, "money": 10, "msg": "物理空间的抽离感依然无法消散。你感到自己与周围环境隔着一层厚厚的玻璃，感官反应变得迟钝。"}
                ]
            },
            {
                "text": "播放重低音的白噪音，试图用听觉刺激来压制视觉上的异常反馈",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 90, "msg": "物理噪音起到了掩盖作用。你熬过了最艰难的阶段，完成了数据交付，拿到了应得的报酬。"},
                    {"give_wound": "w_iq_cranial_neuralgia", "energy": 0, "hunger": 0, "money": 0, "msg": "听觉与视觉的双重过载彻底击穿了神经防线。剧烈的偏头痛席卷而来，你瘫倒在椅子上无法动弹。"}
                ]
            },
            {
                "text": "注射高浓度的非处方精神兴奋剂，将这种幻觉强行转化为提升处理速度的直觉",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 190, "msg": "极端的化学干预让你进入了超频状态。你以极快的速度完成了清洗，大笔佣金汇入账户。"},
                    {"give_wound": "w_iq_cranial_neuralgia", "energy": 0, "hunger": 0, "money": -40, "msg": "兴奋剂的反噬猛烈发生。你的颅内神经开始异常放电，不仅数据处理失败，还付出了高昂的医药成本。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "编写一段反向视觉锚定程序，在屏幕中央生成一个固定频率的光学标识来稳定心智",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 170, "msg": "心理学与技术的有效结合。你稳定了认知并高效完成了任务，雇主对交付的质量十分满意。"},
                {"give_wound": "w_iq_sensory_deprivation", "energy": 0, "hunger": 0, "money": 30, "msg": "光学标识未能产生锚定作用，反而加剧了现实感的剥离。你在一片虚无的眩晕中勉强提交了残缺的数据。"}
            ]
        }
    },
    {
        "id": "ev_iq4_i1",
        "title": "废弃的服务器",
        "desc": "雇主通过暗网发来了一个废弃数据中心的物理坐标，要求你远程协助现场的清道夫解锁存放核心服务器的恒温柜。在恒温柜开启的监控画面中，你看到服务器机箱的凹槽里卡着一个散发着反光的矿石结构。",
        "options": [
            {
                "text": "指示清道夫小心地拆卸机箱外壳，并承诺将自己这单的部分佣金分给他作为保管费",
                "outcomes": [
                    {"give_item": "item_bismuth_crystal", "energy": -5, "hunger": 0, "money": -20, "msg": "清道夫收了钱并履行了承诺。你消耗了精力协调交接，拿到了这块未经雕琢的天然结晶。"},
                    {"give_item": "item_bismuth_crystal", "energy": -20, "hunger": 0, "money": -50, "msg": "拆卸过程触发了防盗警报，你不得不花费大量时间侵入安保系统进行掩盖。你损失了金钱，但拿到了物品。"}
                ]
            },
            {
                "text": "在解锁成功后，利用控制台权限弹出光驱托盘，试图将该物品直接顶出掉落在清道夫的工具包里",
                "outcomes": [
                    {"give_item": "item_bismuth_crystal", "energy": 0, "hunger": 0, "money": 0, "msg": "精妙的远程物理操控发挥了作用。物品准确掉落并被清道夫带回，你没有付出额外代价。"},
                    {"give_item": None, "energy": -10, "hunger": 0, "money": -30, "msg": "托盘弹出的力度过大，物品掉入了下方的冷却液循环槽中。你白费了力气，并被雇主扣除了操作失误费。"}
                ]
            },
            {
                "text": "放弃对未知物品的好奇，专心提取服务器阵列中的商业机密用于变现",
                "outcomes": [
                    {"give_item": None, "energy": 0, "hunger": 0, "money": 150, "msg": "专注带来了确定的回报。你提取到了高价值的商业数据，雇主下发了额外的提成。"},
                    {"give_item": None, "energy": 0, "hunger": 0, "money": -20, "msg": "服务器数据早已被格式化破坏。你不仅没有拿到任何东西，还因浪费了雇主的资源被倒扣了定金。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "捕捉到清道夫准备私吞该物品的意图，直接锁定现场的安全门权限进行勒索交换",
            "outcomes": [
                {"give_item": "item_bismuth_crystal", "energy": 0, "hunger": 0, "money": 100, "msg": "清道夫被锁死在恒温室内，被迫交出了物品并支付了开门费。你完成了远程的压制。"},
                {"give_item": "item_bismuth_crystal", "energy": -15, "hunger": 0, "money": -40, "msg": "清道夫暴力破坏了安全门。你在对抗中消耗了大量心智，不得不花费资金平息事态，勉强拿到了物品。"}
            ]
        }
    }
],
"corporate_1": [
    {
        "id": "ev_corp1_k1",
        "title": "逾期的病历单",
        "desc": "审核系统推送了一份触发预警的逾期档案。流水明细显示该用户在两天前向某儿童肿瘤医院的对公账户支付了大笔款项，随后在后台提交了宽限三天的还款申请。",
        "options": [
            {
                "text": "利用初审员的有限权限，手动将其档案移入暂缓清算的缓冲池",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -10, "hunger": 0, "money": -15, "msg": "你通过繁琐的后台操作为这个家庭争取了三天时间。系统记录了你的违规操作，你被扣除了当天的绩效补助。"},
                    {"give_wound": None, "karma": 8, "energy": -20, "hunger": -15, "money": -60, "msg": "操作被风控系统拦截。你不得不花费大量精力撰写报告掩盖这次越权，不仅被罚款，还因为加班错过了进食。"}
                ]
            },
            {
                "text": "将其标记为系统无法识别的乱码文件，暂时搁置处理",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "系统将该档案重新排队，你用这种消极的方式规避了立刻将其移交催收的流程。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 30, "msg": "组长发现了被搁置的档案并亲自将其驳回。你收到了组长发放的查缺补漏奖励，看着该用户进入了催收名单。"}
                ]
            },
            {
                "text": "严格按照秒级指标，直接点击驳回并打包移交重度催收部门",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 160, "msg": "机器般的冷酷提高了你的处理效率。这笔不良资产被迅速剥离，你获得了系统自动下发的高额计件奖金。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 40, "msg": "移交过于频繁触发了催收部门的退单。你白白增加了恶业，只拿到了极少量的基础操作费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读取系统底层用于兜底坏账的慈善基金接口，将该账单匿名转入核销名单",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 60, "msg": "你利用公司为了避税设立的慈善通道抹平了这笔债务。你截留了一部分核销手续费，在代码层面完成了救赎。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 80, "msg": "接口调用失败并引起了财务部的注意。你伪造了系统故障的假象，财务部发放了漏洞排查费，但债务未能免除。"}
            ]
        }
    },
    {
        "id": "ev_corp1_k2",
        "title": "收割算法",
        "desc": "公司下发了更新后的初审算法模块。你在对比旧代码时发现，新算法会自动将带有‘低保’、‘助学金’标签的用户划入隐藏手续费最高的次级资金池，并自动绕过人工复核。",
        "options": [
            {
                "text": "编写一段正则替换脚本，在本地终端过滤掉这些敏感标签",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -12, "hunger": 0, "money": -20, "msg": "你的脚本保护了部分底层用户免受极高利率的盘剥。本地终端的算力负荷导致系统卡顿，你被扣减了效率工资。"},
                    {"give_wound": None, "karma": 8, "energy": -25, "hunger": 0, "money": -50, "msg": "脚本与主程序产生冲突。你在排查报错时耗费了大量心力，最终不仅倒贴了维修费用，还被迫停工半日。"}
                ]
            },
            {
                "text": "假装没有看懂算法逻辑，继续机械地执行日常的流水审核",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "你保持了沉默。在这个庞大的资本机器里，你选择闭上眼睛做好一枚螺丝钉。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 35, "msg": "主管在巡查时对你的‘懂事’表示赞赏。你得到了一点口头表扬和微薄的加餐补助。"}
                ]
            },
            {
                "text": "主动优化该算法的检索效率，加快对这类目标用户的收割速度",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 170, "msg": "你为资本递上了更锋利的镰刀。公司的利润曲线出现微小上扬，你分得了丰厚的技术优化提成。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 45, "msg": "优化后的算法出现了误判，将部分高净值客户也划入了高息池。你受到了上级的警告，仅拿到保底奖金。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "洞悉高层对监管部门抽查的担忧，暗中备份阴阳算法的日志用以自保",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 90, "msg": "你留存了致命的证据并向法务部匿名施压。公司被迫暂停了该算法，你获得了一笔封口费性质的风险金。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 120, "msg": "日志备份被内网安全软件拦截。你利用技术手段销毁了本地痕迹，公司为了安抚技术人员下发了普调奖金。"}
            ]
        }
    },
    {
        "id": "ev_corp1_p1",
        "title": "错综的三角债",
        "desc": "系统分配了一批极为复杂的企业三角债流水。这些账目经过多家皮包公司的多重洗钱伪装，你必须在限定的考核时间内，利用数据透视工具标记出真实的资产去向。",
        "options": [
            {
                "text": "建立多维数据透视表，逐笔反查资金的流转节点与时间戳",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -10, "hunger": 0, "money": -15, "msg": "你理清了复杂的资金网络，对信贷风控的底层逻辑有了深刻理解。高强度的脑力劳动让你感到明显的疲劳。"},
                    {"give_wound": None, "prof": 20, "energy": -30, "hunger": 0, "money": -45, "msg": "庞大的数据量导致Excel崩溃。你被迫重做了一大半的工作，不仅扣除了超时罚款，还在电脑前熬红了双眼。"}
                ]
            },
            {
                "text": "套用现成的宏命令进行粗略筛查，放弃对底层账目的深挖",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "现成的工具勉强应付了考核。你在熟悉宏命令的过程中提升了办公软件的熟练度。"},
                    {"give_wound": None, "prof": -10, "energy": 12, "hunger": 0, "money": 0, "msg": "宏命令出现了致命的逻辑错误，导致数据全部乱码。你不得不等待技术支持，在这个空隙里恢复了些许心力。"}
                ]
            },
            {
                "text": "直接将这批死账打上‘资质极差’标签，批量做平账目以完成个人指标",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 140, "msg": "你用最粗暴的方式清理了工作台。高得惊人的审核速度为你带来了当日的最高绩效奖。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 35, "msg": "复核员抽查发现了你的敷衍。你被取消了当天的奖金评定，只拿到最基础的流水处理费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读取账目中隐藏的离岸空壳公司注册特征，编写正则一秒提取核心账户",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 110, "msg": "降维打击般的效率。你瞬间剥开了层层伪装，主管对你的数据挖掘能力十分赞赏，下发了技术突破奖。"},
                {"give_wound": None, "prof": 0, "energy": -20, "hunger": 0, "money": 0, "msg": "正则匹配引起了内网的误报拦截。你在解释原因时耗费了大量口舌，疲惫不堪且一无所获。"}
            ]
        }
    },
    {
        "id": "ev_corp1_p2",
        "title": "崩溃的验证模块",
        "desc": "办公系统的初审可视化验证模块发生崩溃。积压的待审核名单正在疯狂增长，你需要通过命令行直接连接后台数据库，手动执行SQL语句筛选出不良资产的特征码。",
        "options": [
            {
                "text": "翻阅陈旧的数据库文档，谨慎地编写多表联查的SQL语句",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -12, "hunger": 0, "money": -20, "msg": "你成功通过底层操作清理了积压的名单。数据库操作技能大幅度提升，但高度的专注让你耗费了大量心力。"},
                    {"give_wound": None, "prof": 20, "energy": -25, "hunger": 0, "money": -60, "msg": "缺少可视化界面的盲操导致了部分数据锁死。你自费请技术人员暗中修复，损失了金钱和极大的体力。"}
                ]
            },
            {
                "text": "使用基础的单表查询命令，缓慢地分批次处理最紧急的账单",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "稳妥的策略保证了不出错。你在反复的基础敲击中夯实了命令行操作的熟练度。"},
                    {"give_wound": None, "prof": -10, "energy": 0, "hunger": -15, "money": 0, "msg": "处理速度太慢导致大量表单超时。你被主管严厉批评，饥饿感伴随着挫败感逐渐蔓延。"}
                ]
            },
            {
                "text": "利用系统故障的空档，编写脚本伪造出自己正在高频审核的假象",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 150, "msg": "你用欺骗手段度过了这段真空期。系统结算了极高的虚假工作量提成，你获得了大笔进账。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 25, "msg": "伪造的日志被防火墙记录。你面临了行政警告，被扣减了当月的大部分绩效，仅保留底薪。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "捕捉到数据库缓存的内存泄漏点，输入终端指令直接释放拥堵的线程",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 95, "msg": "你从根本上解决了系统拥堵。可视化模块重新上线，运维部门为你申请了一笔特殊的排障奖金。"},
                {"give_wound": None, "prof": 0, "energy": -25, "hunger": 0, "money": 40, "msg": "释放线程导致了瞬间的数据丢失风险。你在惊恐中强行中止了操作，耗尽了心力，只拿到微薄的补偿。"}
            ]
        }
    },
    {
        "id": "ev_corp1_w1",
        "title": "高对比度的矩阵",
        "desc": "为了在财报日前赶完季度指标，主管要求全组关闭走廊的主照明，在昏暗的环境中连续审核高对比度的电子账单。屏幕上密集的黑白数字矩阵以极快的速度滚动。",
        "options": [
            {
                "text": "调低显示器对比度，眯着眼睛依靠残影和经验进行模糊判定",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 30, "msg": "物理减光保护了你的视神经。虽然误判率略有上升，但你依然拿到了基础的流水审核费。"},
                    {"give_wound": "w_iq_tension_headache", "energy": 0, "hunger": 0, "money": 15, "msg": "长时间的眯眼使得眼轮匝肌极度紧绷。颅周肌肉的收缩引发了深层的钝痛，你勉强支撑到了下班。"}
                ]
            },
            {
                "text": "点上眼药水，强迫自己死死盯住不断刷新的高速数据流",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 80, "msg": "你用透支生理极限的方式保持了高精度的产出。主管对你的效率非常满意，下发了绩效奖金。"},
                    {"give_wound": "w_iq_tension_headache", "energy": -5, "hunger": 0, "money": 15, "msg": "视觉中枢的过载引发了严重的神经衰弱。额叶的紧束感让你无法思考，只换来了极少的计件费。"}
                ]
            },
            {
                "text": "服用违禁的提神药物，在极致的病态专注中完成超越极限的单量",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 170, "msg": "化学物质压制了所有的疲倦。你如同精密的扫描仪般处理了海量数据，获得了顶格的单日奖金。"},
                    {"give_wound": "w_iq_tension_headache", "energy": 0, "hunger": 0, "money": -30, "msg": "药效消退后迎来了毁灭性的血管收缩。剧烈的头痛让你倒在键盘上，不仅被扣了工时，还要承担药物费用。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "编写一段正则过滤代码，让背景颜色根据数字密度自动平滑过渡",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 120, "msg": "技术手段完美中和了恶劣的环境。你不仅保护了自己，还顺便提升了审核效率，获得了技术奖励。"},
                {"give_wound": "w_iq_tension_headache", "energy": 0, "hunger": 0, "money": 20, "msg": "颜色过渡脚本引起了显卡驱动的闪屏。突发的频闪直接诱发了你的偏头痛，你在眩晕中领到了一点补偿。"}
            ]
        }
    },
    {
        "id": "ev_corp1_w2",
        "title": "恶性违约录音",
        "desc": "催收部门转来了一份包含大量恶性违约记录的音频附件库。你需要戴着劣质的监听耳机，逐条听取这些充满绝望哭喊、极端辱骂和歇斯底里情绪的录音，以提取他们隐藏的财产线索。",
        "options": [
            {
                "text": "将音量调到最低，仅凭音频波形的起伏峰值来跳过无用的情绪发泄",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 35, "msg": "你规避了大部分的精神污染。凭借波形分析，你勉强提取了部分线索，赚取了基础报酬。"},
                    {"give_wound": "w_intuition_cognitive_dissociation", "energy": 0, "hunger": 0, "money": 15, "msg": "漏音依然将那些绝望的词汇刺入耳膜。大脑为了自我保护切断了部分情感连接，你感到了阵阵解离。"}
                ]
            },
            {
                "text": "保持正常音量，强迫自己像机器一样过滤其中的有效数字和地址",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 85, "msg": "你以极高的专业素养剥离了有效信息。大量的隐藏资产被查出，催收部门为你划拨了线索提成。"},
                    {"give_wound": "w_intuition_cognitive_dissociation", "energy": -5, "hunger": 0, "money": 0, "msg": "高浓度的负面情绪输入导致了神经中枢的异常。你对声音刺激变得极度麻木，在浑噩中结束了工作。"}
                ]
            },
            {
                "text": "循环播放最高压的辱骂录音，试图从中逆向推演对方的心理防线漏洞",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 180, "msg": "你在极端的心理对抗中找到了突破口。这份深度的心理分析报告被高价买走，你获得了丰厚的额外赏金。"},
                    {"give_wound": "w_intuition_cognitive_dissociation", "energy": 0, "hunger": 0, "money": -20, "msg": "反复的听觉折磨彻底摧毁了你的共情屏障。你陷入了严重的现实抽离感，不仅评估失败还被罚款。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "利用语音识别开源库，将所有音频批量转化为去除语气词的纯文本文件",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 130, "msg": "冰冷的文本彻底去除了情绪的毒素。你高效率地提取了所有地址，并获得了跨部门的协作奖金。"},
                {"give_wound": "w_intuition_cognitive_dissociation", "energy": 0, "hunger": 0, "money": 25, "msg": "转录软件在处理极端尖叫时发出了刺耳的错误蜂鸣。突发的声学刺激诱发了你的解离症状，仅拿到少量保底。"}
            ]
        }
    },
    {
        "id": "ev_corp1_i1",
        "title": "抵债的杂物箱",
        "desc": "催收外包团队送来一箱从某个破产工作室强制执行来的个人杂物，要求你进行初步的价值分拣。在成堆的过期票据和廉价的塑料夹纸板底层，压着一枚透明的干花树脂书签。",
        "options": [
            {
                "text": "避开监控的扫射角度，装作清理废纸将其滑入自己的袖管",
                "outcomes": [
                    {"give_item": "item_resin_flower_bookmark", "energy": -10, "hunger": 0, "money": -15, "msg": "你保持着刻板的表情完成了藏匿。虽然因为分心导致初审速度下降被扣了钱，但你得到了这枚凝固的植物。"},
                    {"give_item": "item_resin_flower_bookmark", "energy": -20, "hunger": 0, "money": -50, "msg": "巡场的主管在你身后停顿了很久。你被迫交了一笔纪律罚款才蒙混过关，但死死将书签护在了衣兜里。"}
                ]
            },
            {
                "text": "将其与一堆无用的订书钉混在一起，光明正大地倒进自己的杂物盒",
                "outcomes": [
                    {"give_item": "item_resin_flower_bookmark", "energy": 0, "hunger": 0, "money": 0, "msg": "在资本的眼中这些东西毫无变现价值。你没有受到任何阻拦，将其安静地收好。"},
                    {"give_item": None, "energy": -10, "hunger": 0, "money": -25, "msg": "组长恰好需要找几个回形针，翻动杂物盒时顺手将这枚书签扔进了垃圾桶。你白白损失了心情和部分绩效。"}
                ]
            },
            {
                "text": "快速将箱子里的少量电子废品挑出，连同这枚书签直接卖给楼下的收废品老头",
                "outcomes": [
                    {"give_item": None, "energy": 0, "hunger": 0, "money": 150, "msg": "你将一切微小的剩余价值榨干。收废品的老头给出了不错的价格，你获得了实打实的账面资金。"},
                    {"give_item": None, "energy": 0, "hunger": 0, "money": -20, "msg": "老头嫌弃这堆东西太破，拒绝了交易。你浪费了宝贵的工间休息时间，空手而归。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "发现箱子夹层里藏有该工作室转移资产的优盘，直接上交优盘并索要该书签作为奖励",
            "outcomes": [
                {"give_item": "item_resin_flower_bookmark", "energy": 0, "hunger": 0, "money": 90, "msg": "主管对你找出的核心证据极为满意。他大方地将这枚‘不值钱的废品’赏给了你，并下发了奖金。"},
                {"give_item": "item_resin_flower_bookmark", "energy": -15, "hunger": 0, "money": -30, "msg": "优盘带有防爆装置导致数据损毁。主管恼羞成怒地扣除你的报酬，但对你拿走的这枚书签不屑一顾。"}
            ]
        }
    }
],
"corporate_2": [
    {
        "id": "ev_corp2_k1",
        "title": "冻结的抚养费",
        "desc": "系统提示一名被标记为次级资质的债务人账户刚刚转入了一笔资金。流水附言显示这是用于支付特定医疗费用的款项。按照合规流程，这笔钱将在三十秒后被程序自动冻结并划扣至资方托管账户。",
        "options": [
            {
                "text": "利用管理员权限，提交一份格式错误的冻结指令以触发系统重试机制",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -10, "hunger": 0, "money": -20, "msg": "你利用系统的报错机制为该账户争取了二十四小时的缓冲期。后台审计记录了你的异常操作，扣除了当日的合规绩效金。"},
                    {"give_wound": None, "karma": 8, "energy": -25, "hunger": 0, "money": -60, "msg": "系统拦截了错误的指令并触发了风控警报。你被迫填写了大量的事故说明报告，被处以违规操作罚款。"}
                ]
            },
            {
                "text": "将该账户的处理优先级调至最低，延缓自动划扣的执行顺序",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "程序在处理完其他海量数据后才轮到该账户，债务人在此期间转移了资金。你回到了日常的审核工作中。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 35, "msg": "系统算力过剩，不到两分钟便处理完毕。冻结程序如期执行，你收到了一笔极少的合规流转费。"}
                ]
            },
            {
                "text": "手动点击立刻执行冻结，并申请高风险资产的秒级保全奖金",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 170, "msg": "资金瞬间被切断并划入公司账户。你执行了完美的保全操作，获得了该笔资产的高额提成。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 45, "msg": "债务人提前设置了转出规则，系统仅冻结到了部分零头。你只拿到了微薄的基础操作费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读取数据库中其他债权人的冻结排队序列，提交司法争议将账户锁死在中间状态",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 80, "msg": "你制造了跨机构的管辖权冲突，资金被暂时冻结在谁也无法划扣的监管账户中。你获取了处理复杂资产的内部奖励。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 140, "msg": "争议提交失败，资方强制执行了划扣。为了避免追责，主管给你发放了一笔封口费，让你抹除操作日志。"}
            ]
        }
    },
    {
        "id": "ev_corp2_k2",
        "title": "爆雷的通讯录",
        "desc": "你正在处理一批暴雷P2P平台的受害者档案。系统要求你启动最高频次的自动化催收程序，对其中一名债务人通讯录里的三百名亲友进行无差别的短信与语音轰炸。",
        "options": [
            {
                "text": "在导入通讯录之前，手动剔除其中带有‘医院’、‘学校’等敏感后缀的号码",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -15, "hunger": 0, "money": -30, "msg": "你通过繁琐的筛选减少了部分伤害。处理速度大幅下降导致你未能完成当日配额，被扣除了工时费。"},
                    {"give_wound": None, "karma": 8, "energy": -30, "hunger": 0, "money": -80, "msg": "数据清洗引发了系统的完整性校验报错。你被安全部门约谈，不仅损失了金钱，精神也受到了极大的消耗。"}
                ]
            },
            {
                "text": "将轰炸程序的发送频率下调至最低限度",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "程序以极缓慢的速度执行。你减轻了对债务人社交圈的破坏，安静地注视着屏幕上的进度条。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 40, "msg": "主管察觉了程序的迟缓，直接在后台恢复了最高频率。你收到了一笔执行费，催收如期展开。"}
                ]
            },
            {
                "text": "直接点击一键全选，开启最高级别的暴力催收协议",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 190, "msg": "全自动程序瞬间淹没了三百人的通信网络。极其高效的施压迫使债务人立刻还款，你获得了高昂的回款抽成。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 50, "msg": "过度密集的轰炸被运营商的防骚扰系统拦截。你的工号被短期封禁，仅收到了保底工资。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "查阅该档案的隐藏资产明细，发现一份未被清算的商业保险并向资方举报",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 110, "msg": "你叫停了通讯录轰炸，用一条更有价值的资产线索换取了资方的妥协。你获得了线索挖掘奖金。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 160, "msg": "资方拿到了保险线索，但依然要求继续执行轰炸。你无法阻止他们，只能默默收下这笔高额的线索费。"}
            ]
        }
    },
    {
        "id": "ev_corp2_p1",
        "title": "交叉查封",
        "desc": "多家金融机构正同时尝试查封一家违约科技公司的剩余资产。你需要分析其错综复杂的壳公司架构，抢在其他债权人的爬虫脚本之前，锁定并冻结真实的资金回流账户。",
        "options": [
            {
                "text": "编写多维度的追踪脚本，顺着工商大数据的变更记录进行深层溯源",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -12, "hunger": 0, "money": -25, "msg": "你理清了复杂的企业图谱，成功锁定了目标。你的数据挖掘熟练度上升，但付出了高强度的脑力消耗。"},
                    {"give_wound": None, "prof": 20, "energy": -35, "hunger": 0, "money": -65, "msg": "庞大的数据量导致分析软件崩溃。你在重启系统后错失了最佳时机，并被扣除了延误罚金。"}
                ]
            },
            {
                "text": "利用历史交易模型的相似度，使用启发式算法盲猜主账户",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "算法命中了概率最高的节点。你完成了资产的提前锁定，积累了风控模型的实战经验。"},
                    {"give_wound": None, "prof": -10, "energy": 15, "hunger": 0, "money": 0, "msg": "算法猜错了目标，你查封了一个空壳账户。在等待系统解封指令的间隙，你获得了一段休息时间。"}
                ]
            },
            {
                "text": "放弃溯源，随意查封几个表层账户以应付系统下达的操作指标",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 160, "msg": "你用最少的时间堆砌了工作量。高数量的操作记录让你在本月的绩效评定中获得了高额奖金。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 45, "msg": "合规审计发现了你的无效查封。你的奖金被驳回，仅剩下一部分基础的数据处理费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "截获竞争对手API的请求频次，预判他们的目标并在毫秒级差距内完成截胡",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 130, "msg": "你利用对手的算力为自己指路。完美的截胡让资方收回了大笔坏账，你得到了破格的奖金发放。"},
                {"give_wound": None, "prof": 0, "energy": -30, "hunger": 0, "money": 0, "msg": "截胡操作引发了底层数据锁死。你在高压下排除了系统故障，未能抢到资产，精神感到极其疲倦。"}
            ]
        }
    },
    {
        "id": "ev_corp2_p2",
        "title": "脱敏的边界",
        "desc": "新出台的数据安全法要求在导出逾期名单时进行严格的身份信息脱敏，但外部的暴力催收团队需要这些明文数据来施压。主管要求你找到一种既能通过合规审查，又能让催收团队获取信息的方案。",
        "options": [
            {
                "text": "重写导出模块，使用一种冷门的非对称可逆哈希算法对核心数据进行加密",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -15, "hunger": 0, "money": -20, "msg": "你在合规与违规的边缘完成了技术妥协。你对加密算法的掌握加深，但因开发超时被扣除了部分奖金。"},
                    {"give_wound": None, "prof": 20, "energy": -35, "hunger": 0, "money": -70, "msg": "加密脚本与现有的数据库发生冲突。你花费了大量精力修复错误，承担了数据损耗的罚款。"}
                ]
            },
            {
                "text": "在脱敏文本的末尾，利用零宽字符将真实数据隐写进去",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "隐写术完美骗过了合规扫描软件。你将信息传递给了催收组，自身的技术手段得到了验证。"},
                    {"give_wound": None, "prof": -10, "energy": 0, "hunger": -15, "money": 0, "msg": "零宽字符在部分老旧系统中显示为乱码。催收组投诉了你的文件，你因为返工错过了进食时间。"}
                ]
            },
            {
                "text": "直接通过私人的加密阅后即焚软件发送明文表格，随后删除本地日志",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 170, "msg": "抛弃规则带来了最高的效率。催收团队迅速回款，主管用私人账户给你转了一大笔绩效。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 40, "msg": "私人软件的传输被网管系统拦截。你面临了合规警告，只拿到了一点封口费性质的底薪。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "逆向分析合规审计软件的抽样算法，将敏感数据分布在绝对不会被抽查的区间",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 140, "msg": "你从底层逻辑上愚弄了审查机制。明文数据安全移交，你的系统漏洞利用能力达到了极高的水平。"},
                {"give_wound": None, "prof": 0, "energy": -30, "hunger": 0, "money": 0, "msg": "审计软件在更新后改变了抽样规则。你在极度紧张中紧急撤回了文件，耗尽了心力且一无所获。"}
            ]
        }
    },
    {
        "id": "ev_corp2_w1",
        "title": "威胁热线",
        "desc": "一名面临房产被强制法拍的债务人绕过了前置客服，拨通了你的专线。他情绪极其不稳定，声称如果房子被查封，就会立刻在公司楼下采取极端暴力手段。按照条例，你必须维持通话以完成定位追踪。",
        "options": [
            {
                "text": "静音麦克风，严格执行拖延程序的既定话术，不做任何私人回应",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 50, "msg": "定位程序运行完毕。你冷漠地挂断了电话，获得了应对高危客户的标准化补贴。"},
                    {"give_wound": "w_iq_cerebral_vasospasm", "energy": 0, "hunger": 0, "money": 20, "msg": "听筒里传来的歇斯底里的吼叫依然引发了你的生理应激。你的血管剧烈收缩，偏头痛开始发作。"}
                ]
            },
            {
                "text": "用冰冷且专业的法律词汇对其进行心理打压，彻底摧毁其意志",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 100, "msg": "对方在严密的逻辑压迫下陷入了绝望的沉默。定位成功，你获得了处置高危事件的奖金。"},
                    {"give_wound": "w_intuition_depersonalization", "energy": 0, "hunger": 0, "money": 0, "msg": "你完美扮演了冷酷机器的角色。但在挂断电话后，你发现自己已经无法对任何求救信号产生情绪波动。"}
                ]
            },
            {
                "text": "刻意用激烈的言辞激怒对方，迫使其在电话中停留更长时间以确保定位精度",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 210, "msg": "对方被彻底激怒并在谩骂中被精确定位。安保部门迅速行动将其控制，你获得了极高的风险阻断奖金。"},
                    {"give_wound": "w_intuition_depersonalization", "energy": 0, "hunger": 0, "money": -40, "msg": "这种极致的恶意交互让你的心理防御机制彻底断裂。你不仅遭到了对方的诅咒，还因过度刺激被扣除了心理评估费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "识别出其语气的虚弱，意识到他只想求取宽限期，迅速给出苛刻的重组方案",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 180, "msg": "你在悬崖边拉住了他。对方接受了重组方案，你不仅化解了危机，还赚取了债务重组的佣金。"},
                {"give_wound": "w_iq_cerebral_vasospasm", "energy": 0, "hunger": 0, "money": 30, "msg": "重组方案在录入时遭遇了网络延迟。你在高压下强行推进流程，引发了严重的神经痛，只拿到了底薪。"}
            ]
        }
    },
    {
        "id": "ev_corp2_w2",
        "title": "死锁的系统",
        "desc": "在执行月末的自动化查封批处理时，系统遭遇了复杂的交叉持股账户群，陷入了无限循环的逻辑死锁。如果不立即手动终止冲突进程，整个部门的数据库将面临崩溃。",
        "options": [
            {
                "text": "隔离自身的操作终端，通过慢速的单线程指令逐一结束挂起进程",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 40, "msg": "你安全地规避了系统崩溃。虽然处理速度极慢，但你拿到了基础的排障费。"},
                    {"give_wound": "w_iq_cerebral_vasospasm", "energy": 0, "hunger": 0, "money": 15, "msg": "屏幕上疯狂闪烁的报错代码对视觉中枢造成了压迫。你的脑血管发生痉挛，视野边缘出现了盲点。"}
                ]
            },
            {
                "text": "执行批量的强制终止命令，承担部分有效查封指令被连带取消的风险",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 90, "msg": "你迅速解除了数据库的危机。主管认可了你的果断，下发了应急处理奖金。"},
                    {"give_wound": "w_iq_cerebral_vasospasm", "energy": 0, "hunger": 0, "money": 0, "msg": "强制终止导致数据表产生大量碎片。你在后续清理碎片的高强度作业中诱发了强烈的偏头痛。"}
                ]
            },
            {
                "text": "直接通过底层接口修改内存指针，在不丢失指令的情况下强行解开死锁",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 200, "msg": "堪称艺术的底层急救。你保住了所有的数据和指令，公司高层对你的技术能力给予了重赏。"},
                    {"give_wound": "w_iq_cerebral_vasospasm", "energy": 0, "hunger": 0, "money": -50, "msg": "内存指针的修改引发了暂时的内存溢出。你在极度紧张中强行维持操作，不仅被罚款，还遭受了严重的神经损伤。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "分析内存堆栈的结构，精准定位到引发死锁的单一错误线程并将其击杀",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 170, "msg": "你像外科医生一样切除了病灶。系统瞬间恢复流畅，你获得了运维部门发放的技术津贴。"},
                {"give_wound": "w_intuition_depersonalization", "energy": 0, "hunger": 0, "money": 25, "msg": "在海量的堆栈数据中寻找错误源让你的意识陷入了短暂的迷失。你在虚无感中拿到了少量的补偿。"}
            ]
        }
    },
    {
        "id": "ev_corp2_i1",
        "title": "查封的抵押物",
        "desc": "一批被强制执行的实物抵押品正等待录入系统进行拍卖。在满地的二手电子产品和名牌包堆里，一个被撬开的小型保险箱边缘，掉落出一个没有标签的木盒，里面装着一串白瓷风铃。",
        "options": [
            {
                "text": "在登记清册上做手脚，将其标记为无价值的空包装盒并拿走",
                "outcomes": [
                    {"give_item": "item_ceramic_wind_chime", "energy": -10, "hunger": 0, "money": -25, "msg": "你篡改了记录。因为在造假上耗费了精力且操作缓慢，你被扣除了部分绩效，但风铃安稳地躺在你的包里。"},
                    {"give_item": "item_ceramic_wind_chime", "energy": -25, "hunger": 0, "money": -60, "msg": "你的行为引起了审计员的注意。你被迫缴纳了违纪罚款才平息了怀疑，付出了惨痛的代价保住了物品。"}
                ]
            },
            {
                "text": "趁着审计员转身去核对其他物品时，极其自然地将其滑入自己的手提袋",
                "outcomes": [
                    {"give_item": "item_ceramic_wind_chime", "energy": 0, "hunger": 0, "money": 0, "msg": "整个过程没有引起任何人的警觉。你没有花费一分钱就拿到了这件质朴的物品。"},
                    {"give_item": None, "energy": -15, "hunger": 0, "money": -35, "msg": "风铃的碰撞发出了一声清脆的声响。你立刻停下动作，被审计员警告并扣除了当日的部分补贴。"}
                ]
            },
            {
                "text": "将其登记为具有艺术价值的摆件，通过提高估值来获取拍卖佣金分成",
                "outcomes": [
                    {"give_item": None, "energy": 0, "hunger": 0, "money": 150, "msg": "拍卖行认可了你的估值。这串风铃被转化为一笔可观的现金，汇入了你的工资账户。"},
                    {"give_item": None, "energy": -10, "hunger": 0, "money": -20, "msg": "鉴定师认为这只是普通的工艺品，拒绝提高估值。你浪费了时间，还被扣减了评估效率分。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "看到原主人的附言说明这是毫无价值的仿品，主动提出帮审计员清理垃圾",
            "outcomes": [
                {"give_item": "item_ceramic_wind_chime", "energy": 0, "hunger": 0, "money": 80, "msg": "审计员不仅让你拿走了风铃，还因为你帮忙减轻了工作量而给你划拨了一笔清理费。"},
                {"give_item": "item_ceramic_wind_chime", "energy": -10, "hunger": 0, "money": -30, "msg": "审计员让你拿走物品，但随后以管理不善为由扣除了你负责区域的维护费。你获得了风铃，损失了金钱。"}
            ]
        }
    }
],
"hospital_1": [
    {
        "id": "ev_hos1_k1",
        "title": "偷药的哥哥",
        "desc": "在特需病房外的污物通道，你抓住了一个身形瘦弱的男孩。他偷偷潜入是为了翻找VIP病房丢弃的进口退烧药残液，以救治他重病的妹妹。他的手臂上布满了密集的廉价卖血针孔，护士长要求你立刻将其移交保卫科处理。",
        "options": [
            {
                "text": "放他离开，并从自己的份额里拿出一盒常规退烧药塞给他",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -10, "hunger": 0, "money": -15, "msg": "男孩紧紧攥着药盒消失在楼梯间。你承担了药物损耗的赔偿，但阻止了一场即将在底层发生的悲剧。"},
                    {"give_wound": None, "karma": 8, "energy": -20, "hunger": 0, "money": -40, "msg": "护士长在监控中发现了你的徇私。你被判定为严重违纪并扣除绩效，在极度的疲惫中替他承担了代价。"}
                ]
            },
            {
                "text": "假装没抓住，任由他带着翻到的废弃药瓶逃入消防通道",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "你通过消极怠工放走了他。在系统的记录中这只是一次普通的失误，你回到了日常的清理工作中。"},
                    {"give_wound": None, "karma": -8, "energy": 0, "hunger": 0, "money": 30, "msg": "男孩被另一名护工死死按住并扭送保卫科。你作为第一目击者，分到了极少的一点抓获奖励。"}
                ]
            },
            {
                "text": "将其强行制服并扭送保卫科，换取安保经费的线索提成",
                "outcomes": [
                    {"give_wound": None, "karma": -10, "energy": 0, "hunger": 0, "money": 150, "msg": "冰冷的规则碾碎了弱者。男孩被带走时发出了绝望的哭喊，而你的账户中汇入了安保科下发的高额赏金。"},
                    {"give_wound": None, "karma": -12, "energy": 0, "hunger": 0, "money": 40, "msg": "男孩在绝境下爆发出极大的力量挣脱了你。你仅因为提供了行踪线索而拿到了微薄的基础跑腿费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读取护士长私下倒卖药品的把柄，要挟其直接开具一份合规的处方药",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 80, "msg": "黑吃黑的手段发挥了作用。护士长被迫提供了完好的药品，并倒贴了一笔封口费，男孩安全离开。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 130, "msg": "护士长直接调用保安驱逐了男孩。为了平息你的要挟，她用公司账户划拨了资金封你的口，你收下了钱。"}
            ]
        }
    },
    {
        "id": "ev_hos1_k2",
        "title": "废弃的靶向药",
        "desc": "在清理特需病房的医疗废弃物时，你发现垃圾袋底层藏着几盒未拆封的昂贵进口靶向药。这大概率是离世富豪家属随手丢弃的，而普通病区有大量患者无力承担这种药物。",
        "options": [
            {
                "text": "剥去药品的外包装，将其匿名放置在普通病区护士站的接诊台上",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -12, "hunger": 0, "money": -20, "msg": "你通过隐蔽手段完成了药品的转移。避开监控耗费了较多体力，但这批物资去到了该去的地方。"},
                    {"give_wound": None, "karma": 8, "energy": -20, "hunger": 0, "money": -70, "msg": "护士长发现了你的异常举动。虽然没有报警，但以私自夹带物资为由扣除了你当月的劳务补贴。"}
                ]
            },
            {
                "text": "按照医疗垃圾的处理规定，将其直接投入高温焚烧炉的传送带",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "高价值药品化为灰烬。你遵守了冷酷的系统规范，未产生任何波澜。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 35, "msg": "焚烧站的锅炉工截留了这批药，分给了你一笔封口费。你默认了这种利益交换。"}
                ]
            },
            {
                "text": "联系长期游走在医院后巷的黄牛，以低于市场价的价格整批出售",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 160, "msg": "黄牛迅速完成了回收。巨额的灰色资金汇入你的账户，你在医疗资源的流转中获取了最高利润。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 45, "msg": "黄牛以药品批号无法溯源为由强行压价。你急于脱手，仅获取了小部分的利润分成。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "调取富豪家属的捐赠意愿，伪造一份定向捐助授权书将其合法合规化",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 100, "msg": "文书的伪造赋予了药物合法的流转身份。普通患者得到了救治，院方为你下发了物资回收奖励。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 140, "msg": "授权书在录入系统时触发了格式错误。你将其转卖给内部药房平账，依然获取了丰厚的差价收益。"}
            ]
        }
    },
    {
        "id": "ev_hos1_p1",
        "title": "错分的感染物",
        "desc": "新来的实习护士将带有强传染性的引流废液混入了普通生活垃圾袋。院感科的核查组将在十分钟后抵达该楼层，如果被查出，整层楼的护工都将被停职罚款。",
        "options": [
            {
                "text": "戴上双层橡胶手套，徒手将混合垃圾袋内的感染物重新分离",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -15, "hunger": 0, "money": -10, "msg": "你通过危险的人工操作纠正了分类错误。院感排查顺利通过，你的专业熟练度有所上升。"},
                    {"give_wound": None, "prof": 20, "energy": -25, "hunger": 0, "money": -50, "msg": "分离过程中废液发生了轻微泄漏。你耗费了大量消毒剂进行二次清洗，并赔偿了部分耗材费用。"}
                ]
            },
            {
                "text": "使用便携式紫外线灯，快速照射筛选出带有荧光反应的违规包装",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "物理器械提升了筛选效率。危机解除，你对医疗环境的排障机制有了更深的了解。"},
                    {"give_wound": None, "prof": -10, "energy": -20, "hunger": 0, "money": 0, "msg": "紫外线灯电量耗尽导致排查失败。你在核查组到达前经历了严重的精神紧绷与体力消耗。"}
                ]
            },
            {
                "text": "直接封死该垃圾桶的盖子，将其推入无人使用的废弃杂物间掩人耳目",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 140, "msg": "简单的掩盖规避了核查。你利用节省下的时间完成了其他病房的有偿跑腿服务，获取了额外收入。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 35, "msg": "杂物间的异味最终引起了注意。你遭到了罚款，收益仅勉强覆盖当天的伙食。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读取核查组的行进路线，规划出一条完美的避让通道将垃圾车运出大楼",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 100, "msg": "你精准地利用了路线的时间差。违规垃圾被转移出视线，后勤主管对你的统筹能力给予了现金奖励。"},
                {"give_wound": None, "prof": 0, "energy": -30, "hunger": 0, "money": 40, "msg": "货梯的突然检修打断了计划。你在周旋中极度疲劳，最终只获得了少量的风险补助。"}
            ]
        }
    },
    {
        "id": "ev_hos1_p2",
        "title": "狂躁的谵妄症",
        "desc": "特需病房内，一名伴有严重谵妄的术后老人突然发狂，试图拔除身上的静脉输液管和导尿管。当班护士正在处理其他抢救，指令你立刻控制住患者的物理行动。",
        "options": [
            {
                "text": "使用约束带，严格按照受力标准将其四肢固定在床架上",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -12, "hunger": 0, "money": -15, "msg": "标准化的物理束缚防止了管路脱落。你在抗衡患者的力量时消耗了体力，专业评级提升。"},
                    {"give_wound": None, "prof": 20, "energy": -25, "hunger": 0, "money": -45, "msg": "患者的剧烈挣扎损坏了部分床体护栏。你在控制局面的同时，个人承担了病房设施的折损费。"}
                ]
            },
            {
                "text": "播放一段特定频率的白噪音音频，尝试诱发其脑电波趋于平缓",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "声学干预有效降低了患者的应激水平。你掌握了非接触式的患者情绪安抚技巧。"},
                    {"give_wound": None, "prof": -10, "energy": 0, "hunger": -20, "money": 0, "msg": "音频导致患者更加烦躁。应对失败，你在随后的机械压制中错过了营养补充的时间。"}
                ]
            },
            {
                "text": "反锁病房门以防其跑出，任由其挣脱管路以节省自身体力",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 150, "msg": "隔离策略让你规避了物理对抗。利用这段时间，你处理了其他高净值患者的私下委托并获利。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 30, "msg": "管路脱落导致了满地的医疗污渍。你在后续的清洁工作中耗费了精力，仅拿到底薪。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "识别出其幻觉中的特定战争场景，用相应的军用指令口吻要求其保持静止",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 110, "msg": "角色扮演完美契合了患者的谵妄逻辑。患者迅速配合，护士长对你的临场反应下发了专项奖金。"},
                {"give_wound": None, "prof": 0, "energy": -25, "hunger": 0, "money": 35, "msg": "指令的下达消耗了极高的专注力。虽然控制了患者，但神经的高度紧绷让你陷入了深度的疲惫。"}
            ]
        }
    },
    {
        "id": "ev_hos1_w1",
        "title": "高压血流",
        "desc": "在协助搬运患者进行检查的途中，患者股动脉处的穿刺封堵器突然破裂。带有余温的高压血液呈喷射状喷涌而出，需要立刻施加极强的物理压迫以阻断失血。",
        "options": [
            {
                "text": "退后半步，呼叫急诊医生并远远地抛掷无菌毛巾进行掩盖",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 35, "msg": "你通过保持距离规避了血液污染。医护接手了抢救，你获取了基础的协助费用。"},
                    {"give_wound": "w_eq_compassion_fatigue", "energy": 0, "hunger": 0, "money": 15, "msg": "血液飞溅的视觉冲击与生命的迅速流逝产生了强烈的对照。你的情感中枢进入了防卫性的钝化状态。"}
                ]
            },
            {
                "text": "佩戴标准的薄款橡胶手套，上前寻找出血点并进行按压",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 85, "msg": "你控制了初步的出血量。抢救流程顺利展开，你得到了科室下发的抢险津贴。"},
                    {"give_wound": "w_eq_compassion_fatigue", "energy": -10, "hunger": 0, "money": 0, "msg": "手套在滑腻的血液中难以发力。持续感知微弱脉搏的过程诱发了深层的共情耗竭，你陷入了情感迟钝。"}
                ]
            },
            {
                "text": "脱去防护阻碍，直接用双手以最大力量死死按压住创口深处",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 170, "msg": "极其原始且有效的物理阻断挽救了患者。家属在事后向你支付了高额的现金感谢费。"},
                    {"give_wound": "w_health_lumbar_sprain", "energy": 0, "hunger": 0, "money": -40, "msg": "发力姿势极其扭曲且持续时间过长。腰部核心肌群发生严重的急性撕裂，你丧失了后续的工作能力。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "识别出输液泵的压力阀故障，直接切断外部加压设备的电源停止循环",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 150, "msg": "从物理源头上降低了血管压力。出血量锐减，你通过精准的器械控制获得了技术补贴。"},
                {"give_wound": "w_health_lumbar_sprain", "energy": 0, "hunger": 0, "money": 25, "msg": "在切断电源的瞬间由于地面湿滑失去了重心。腰椎发生了错位扭伤，你带着疼痛获取了少量补偿金。"}
            ]
        }
    },
    {
        "id": "ev_hos1_w2",
        "title": "超重的移位",
        "desc": "一名体重超过两百斤的深度昏迷患者需要进行床单与尿垫的全面更换。由于家属拒绝进入病房协助，你只能独自一人将其庞大且毫无知觉的躯体进行翻身移位。",
        "options": [
            {
                "text": "缓慢部署机械移位机，通过繁琐的吊带挂钩完成作业",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 40, "msg": "机械辅助保护了你的身体结构。作业时间大幅延长，你仅获取了标准的服务底薪。"},
                    {"give_wound": "w_health_lumbar_sprain", "energy": 0, "hunger": 0, "money": 15, "msg": "移位机的吊带在受力时发生了轻微滑脱。你下意识地使用腰部代偿发力，导致了软组织的急性扭伤。"}
                ]
            },
            {
                "text": "铺设低摩擦系数的滑移垫，利用杠杆原理手动拖拽",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 90, "msg": "物理原理的应用提升了移位效率。你顺利完成了高难度的护理任务，获取了特需服务费。"},
                    {"give_wound": "w_health_lumbar_sprain", "energy": 0, "hunger": 0, "money": -15, "msg": "患者躯体的死重超出了滑移垫的承受极限。腰椎在拖拽的瞬间发生了错位，你支付了止痛药的开销。"}
                ]
            },
            {
                "text": "舍弃辅助工具，直接硬拉强行将其翻转以追求最快的完工速度",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 180, "msg": "极端的爆发力输出压缩了作业时间。你迅速转入了下一个高收益的特需病房，实现了利益最大化。"},
                    {"give_wound": "w_health_lumbar_sprain", "energy": 0, "hunger": 0, "money": -50, "msg": "生物力学的彻底过载。腰部传来的断裂感伴随剧痛，你完全丧失了行动力，并被扣除了剩余订单的定金。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "看穿家属因嫌弃而拒绝协助的心理，出言刺激并索取高昂的单人服务费",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 160, "msg": "家属为逃避责任支付了溢价。你获取了充足的资金用于租用外部液压设备，完成了无损移位。"},
                {"give_wound": "w_eq_compassion_fatigue", "energy": 0, "hunger": 0, "money": 25, "msg": "面对家属对至亲的极度冷漠，你感受到了深层的荒谬。情感系统趋于死寂，你收下了微薄的妥协金。"}
            ]
        }
    },
    {
        "id": "ev_hos1_i1",
        "title": "遗落的半截编织绳",
        "desc": "在清理太平间的一具无名少年遗体时，你发现他僵硬的拳头里死死攥着半截红蓝双色棉线绳。资料显示他为了替妹妹偿还高利贷，签下了非法的器官买卖协议。这半截被割断的编织绳，是他留给这世界的最后一样信物。",
        "options": [
            {
                "text": "强忍着生理不适掰开他僵硬的手指，将这件不具医学价值的遗物收进自己口袋",
                "outcomes": [
                    {"give_item": "item_half_braided_bracelet", "energy": -10, "hunger": 0, "money": -15, "msg": "操作遗体的过程让你感到极度压抑。系统记录了你的违规滞留并扣除了工时费，但你拿到了这半截绳子。"},
                    {"give_item": "item_half_braided_bracelet", "energy": -20, "hunger": 0, "money": -40, "msg": "太平间管理员发现了你的越权行为。你缴纳了高额的纪律罚款才得以脱身，物品最终保留了下来。"}
                ]
            },
            {
                "text": "趁着管理员背过身核对尸牌的空档，用长柄镊子极其隐蔽地将其夹出",
                "outcomes": [
                    {"give_item": "item_half_braided_bracelet", "energy": 0, "hunger": 0, "money": 0, "msg": "精准且隐蔽的物理提取。没有任何人察觉到异常，你将这件沾染着死气的羁绊之物收入囊中。"},
                    {"give_item": None, "energy": -10, "hunger": 0, "money": -25, "msg": "镊子打滑导致物品掉入了遗体推车的深层夹缝中。你未能获取物品，并因清理缓慢遭到训斥。"}
                ]
            },
            {
                "text": "按照规定将其标记为医疗垃圾，直接放入高温焚烧袋以换取处理津贴",
                "outcomes": [
                    {"give_item": None, "energy": 0, "hunger": 0, "money": 140, "msg": "冰冷的规章覆盖了生前的羁绊。你执行了标准的销毁流程，获取了财务系统自动下发的清理津贴。"},
                    {"give_item": None, "energy": 0, "hunger": 0, "money": -20, "msg": "焚烧袋发生破损导致操作中止。你不仅未能拿到津贴，还被迫承担了二次包装的物料费用。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读取少年残留的执念，在其衣服夹层里找到剩余的微薄现金，并将编织绳一并带走",
            "outcomes": [
                {"give_item": "item_half_braided_bracelet", "energy": 0, "hunger": 0, "money": 80, "msg": "你理解了他的痛苦并接收了他的遗留物。你获得了这枚信物，并在夹层中找到了他生前藏匿的纸钞。"},
                {"give_item": "item_half_braided_bracelet", "energy": -15, "hunger": 0, "money": -30, "msg": "翻找夹层时触动了遗体警报器。你在极度紧张中掩盖了痕迹，消耗了资金疏通关系才将物品带出。"}
            ]
        }
    },
],
"hospital_2": [
    {
        "id": "ev_hos2_k1",
        "title": "绝望的兄妹",
        "desc": "一名衣着破旧的青年背着高烧昏迷的妹妹，在急诊大厅外跪地哀求一个退号。你的主管通过蓝牙耳机催促你立刻上前，用话术将其诱导至收费极高的私立黑诊所，榨干他们身上最后一点生存资金。",
        "options": [
            {
                "text": "指明私立诊所的陷阱，并向其指出公立医院的重症慈善援助通道方向",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -10, "hunger": 0, "money": -20, "msg": "你切断了私立诊所的客源。主管在后台记录了你的违规操作并扣除了底薪，但这对兄妹进入了正确的救治通道。"},
                    {"give_wound": None, "karma": 8, "energy": -20, "hunger": 0, "money": -50, "msg": "主管亲自赶到现场驱逐了你，并当场对你开出了罚单。你在极其疲倦的状态下完成了善后工作。"}
                ]
            },
            {
                "text": "假装正在接听电话，故意将印有公立挂号攻略的宣传单掉落在其手边",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "你通过隐蔽的方式传递了信息。你没有直接违抗指令，回到了日常的潜伏工作中。"},
                    {"give_wound": None, "karma": -8, "energy": 0, "hunger": 0, "money": 35, "msg": "另一名导诊专员迅速将宣传单踢开并带走了这对兄妹。你默认了既定事实，收取了少量的提成转账。"}
                ]
            },
            {
                "text": "运用最高效的焦虑放大话术，迫使其立刻跟随你前往私立诊所办理高息分期",
                "outcomes": [
                    {"give_wound": None, "karma": -10, "energy": 0, "hunger": 0, "money": 170, "msg": "绝望的情绪被完美转化为商业利润。青年签下了卖身契般的欠条，你获取了这笔天价医疗费的高额抽成。"},
                    {"give_wound": None, "karma": -10, "energy": 0, "hunger": 0, "money": 45, "msg": "青年的信用资质未能通过分期审核。你耗费了口舌，仅拿到了最低的基础带客费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读取急诊安保人员的记忆，找到一个被黄牛恶意占用的隐蔽号源并直接填入其信息",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 100, "msg": "你利用信息差填补了号源空缺。黄牛被迫放弃名额并向你支付了封口费，重病的女孩顺利就医。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 150, "msg": "黄牛系统识别了异常占号并切断了操作。你以息事宁人为由向黄牛索取了一笔撤退费，放弃了干预。"}
            ]
        }
    },
    {
        "id": "ev_hos2_k2",
        "title": "同行的抢单",
        "desc": "另一家黑心体检机构的导诊员正试图强行拉走一名已经被你判定为缺乏支付能力的独身老人。对方的推拉动作十分粗暴，老人显得极为惊恐。",
        "options": [
            {
                "text": "上前强行介入，拉开该导诊员并掩护老人离开",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -12, "hunger": 0, "money": -20, "msg": "物理干预消耗了大量体力，并引起了同行敌视。你护送老人离开后，错失了该时段的潜在客户。"},
                    {"give_wound": None, "karma": 8, "energy": -25, "hunger": 0, "money": -60, "msg": "同行叫来了外围的打手对你进行了驱赶。你承担了衣服破损的费用，并在冲突中耗尽了精力。"}
                ]
            },
            {
                "text": "退至监控范围内，用手机进行摄像以迫使对方停止粗暴行为",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "录像的动作起到了威慑作用。对方骂骂咧咧地放开了老人，你保持了自身的安全距离。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 35, "msg": "同行看穿了你的虚张声势，直接把老人拖走。事后对方甩给你几张钞票作为封口，你收下了。"}
                ]
            },
            {
                "text": "提出合作，向老人承诺两家机构联合提供‘底价套餐’以瓜分提成",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 170, "msg": "双重施压击溃了老人的防线。这笔残存的养老金被你们彻底榨干，你获取了分账利润。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 45, "msg": "老人在交款前突发不适被急救人员带走。你白费了时间，仅从同行手里要到了一点跑腿费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读取同行害怕便衣执法的心理，报出附近正在巡逻的便衣警号",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 100, "msg": "信息压制让同行落荒而逃。你顺手拿走了同行掉落的高价值客户名单，老人得以脱身。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 140, "msg": "同行并未完全退缩，反而要求你支付信息费才肯放人。你用现金平息了纠纷，截留了其原本的客户资金。"}
            ]
        }
    },
    {
        "id": "ev_hos2_p1",
        "title": "暗访的记者",
        "desc": "一名佩戴隐藏式摄像头的人员向你咨询私立医院的‘专家通道’。其提问逻辑严密，明显是在进行灰色产业链的暗访取证。",
        "options": [
            {
                "text": "使用专业的合规划术进行回应，在长达半小时的对话中不留任何法律漏洞",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -15, "hunger": 0, "money": -20, "msg": "你通过了高强度的逻辑对决。记者无功而返，你对医疗合规边界的掌控力进一步提升，但耗费了大量精力。"},
                    {"give_wound": None, "prof": 20, "energy": -30, "hunger": 0, "money": -60, "msg": "长时间的周旋导致口误，你被迫向主管报备以进行公关抹除。你承担了报备手续费并被停工半日。"}
                ]
            },
            {
                "text": "伪装成普通患者家属，以闲聊的方式岔开所有敏感话题",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "角色扮演切断了对方的取证链条。你化解了危机，并在伪装技巧上获得了经验。"},
                    {"give_wound": None, "prof": -10, "energy": 20, "hunger": 0, "money": 0, "msg": "记者识破了伪装并持续追问。你在逃离纠缠的过程中消耗了体力，进入了长椅休息状态。"}
                ]
            },
            {
                "text": "直接指出其摄像头的位置，索要高额的保密费以提供伪造的爆料素材",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 160, "msg": "利益交换阻断了真实的曝光。记者支付了保密费并带走了假新闻素材，你获得了现金收益。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 40, "msg": "记者拒绝交易并公开了对峙画面。你的工号被暂时冻结，仅依靠底薪度过了审核期。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读出记者正在追踪某个大型黑诊所的网络，为其提供一条精准的引流路径",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 130, "msg": "你利用信息差转移了矛盾。记者支付了线索购买费，你规避了自身风险并展现了极强的情报调度能力。"},
                {"give_wound": None, "prof": 0, "energy": -25, "hunger": 0, "money": 20, "msg": "引流路径触发了黑诊所的反追踪机制。你在清理个人设备痕迹时耗尽了心力，仅得到少量的线索定金。"}
            ]
        }
    },
    {
        "id": "ev_hos2_p2",
        "title": "联合清场",
        "desc": "院方保卫科与联合执法人员突然封锁了门诊大厅的所有主出口，开始逐一核查身份。你的外套内侧还装有数百份私立医院的非法宣传折页。",
        "options": [
            {
                "text": "迅速冲向混乱的急救车下客区，伪装成推平车的工作人员混出封锁线",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -12, "hunger": 0, "money": -15, "msg": "高强度的冲刺与伪装让你成功脱离了封锁。你掌握了极端状况下的撤离技巧，但体能消耗显著。"},
                    {"give_wound": None, "prof": 20, "energy": -25, "hunger": 0, "money": -45, "msg": "冲刺过程中撞翻了医疗器械。你缴纳了折损赔偿金才得以脱身，在极度疲倦中完成了逃离。"}
                ]
            },
            {
                "text": "将宣传册反向折叠，混入患者排队取药的长龙中保持静止",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "融入环境的策略规避了排查。你利用静止状态平息了心跳，对环境隐蔽的理解进一步加深。"},
                    {"give_wound": None, "prof": -10, "energy": 0, "hunger": -25, "money": 0, "msg": "长时间排队耗尽了你的耐心。你在躲避盘问时错过了午餐配给时段，饥饿感明显上升。"}
                ]
            },
            {
                "text": "将宣传册全部投入医疗废物桶，从侧门快步离开大厅",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 150, "msg": "物理销毁截断了证据链。你利用空窗期在院外完成了几单线上拉客，获取了业绩提成。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 30, "msg": "销毁行为被监控记录，你被扣除了全额的物料损失费。仅靠着线上的微薄流水勉强维持。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读取带队主管的巡视盲区，在三楼的防火门后保持绝对静止",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 120, "msg": "精准的站位规避了所有的视线交汇。封锁结束后你立刻恢复了拉客工作，主管对你的存活率下发了奖金。"},
                {"give_wound": None, "prof": 0, "energy": -20, "hunger": 0, "money": 30, "msg": "防火门后积聚了浓重的装修粉尘。你在憋气与静止中耗费了大量体力，最终仅获得了基础的存活补贴。"}
            ]
        }
    },
    {
        "id": "ev_hos2_w1",
        "title": "被围堵的退款者",
        "desc": "几名患者家属意识到被私立医院骗取了高昂的手术费，返回公立大厅寻找当初拉客的导诊员。他们错将你认作目标，带着强烈的敌意将你逼入墙角。",
        "options": [
            {
                "text": "抱住头部蹲下，大声表明自己只是送外卖的无辜人员",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 35, "msg": "示弱姿态减缓了对方的攻击意图。安保随后介入，你领取了公司针对误伤事件的常规补贴。"},
                    {"give_wound": "w_health_blunt_trauma", "energy": 0, "hunger": 0, "money": 15, "msg": "对方的情绪未能立刻平息。你的背部遭受了雨伞与背包的连续钝击，引发了皮下深层血肿。"}
                ]
            },
            {
                "text": "凭借对地形的熟悉，强行推开缺口向地下停车场冲刺",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 85, "msg": "极其惊险的物理突破。你成功摆脱了包围圈，公司因你未造成公关危机而发放了奖金。"},
                    {"give_wound": "w_health_achilles_tendinitis", "energy": 0, "hunger": 0, "money": 0, "msg": "在台阶处的急停变向让你的下肢承受了极限压力。跟腱部位传来撕裂的锐痛，限制了行动能力。"}
                ]
            },
            {
                "text": "抽出随身携带的防身战术笔，挥舞着强行破开包围圈",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 180, "msg": "暴力威慑切断了包围。你安全撤出，主管根据你保护自身携带的名册数据的行为，下发了高额奖励。"},
                    {"give_wound": "w_health_blunt_trauma", "energy": 0, "hunger": 0, "money": -30, "msg": "武器刺激了对方的防卫本能。你在冲突中遭受了更密集的重物击打，不仅受损严重还被扣除了部分罚金。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读取其脑海中真正肇事者的工号特征，快速报出该人员的准确位置",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 160, "msg": "信息转移了矛盾核心。家属立刻离去寻找目标，你截留了公司针对该次冲突发放的全额应急资金。"},
                {"give_wound": "w_health_blunt_trauma", "energy": 0, "hunger": 0, "money": 25, "msg": "家属在离去前依然进行了泄愤式的推搡。你撞向墙壁导致背部挫伤，领取了少量补偿金。"}
            ]
        }
    },
    {
        "id": "ev_hos2_w2",
        "title": "VIP的截留",
        "desc": "公司承诺巨额奖金，要求你在三分钟内，徒步跨越门诊楼至住院部的连廊，赶在公立医院的医生抵达前，将一名高净值VIP患者截流至私立医院的转运车内。",
        "options": [
            {
                "text": "放弃速度，选择经过地下车库的平缓路线以避开人群",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 40, "msg": "缓慢的行进确保了自身的物理安全。虽然错失了截留时机，但拿到了基础的出勤费用。"},
                    {"give_wound": "w_health_achilles_tendinitis", "energy": 0, "hunger": 0, "money": 15, "msg": "车库地面的积水导致你在行进中发生滑脱。强行维持平衡的动作拉伤了跟腱，获得了极少的补偿。"}
                ]
            },
            {
                "text": "徒步冲刺六层楼梯，绕开拥堵的电梯直达连廊",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 90, "msg": "极高的爆发力让你准时抵达了目标点。截留成功，财务系统划拨了项目提成。"},
                    {"give_wound": "w_health_achilles_tendinitis", "energy": 0, "hunger": 0, "money": 0, "msg": "连续的阶梯跨越让下肢负荷达到极限。跟腱滑囊出现急性积液，导致后续工作完全停滞。"}
                ]
            },
            {
                "text": "翻越分诊台护栏，在布满水渍的大厅瓷砖上全速狂奔",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 190, "msg": "完全无视物理风险的极速推进。你完成了看似不可能的任务，拿到了公司承诺的封顶奖金。"},
                    {"give_wound": "w_health_achilles_tendinitis", "energy": 0, "hunger": 0, "money": -40, "msg": "在湿滑地面的全速变向彻底摧毁了力学结构。跟腱撕裂感伴随剧痛，截留失败并损失了预付定金。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "感知到VIP对隐私曝光的恐慌，发送匿名短信指导其从消防通道隐蔽撤出",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 170, "msg": "心理操控替代了物理冲刺。患者自行走向了转运车，你以最少的体能消耗获取了全额截留奖金。"},
                {"give_wound": "w_health_achilles_tendinitis", "energy": 0, "hunger": 0, "money": 20, "msg": "你在发送短信时未注意脚下的线缆。绊倒导致的急停拉伤了脚踝，带着创伤获取了部分佣金。"}
            ]
        }
    },
    {
        "id": "ev_hos2_i1",
        "title": "挣扎的莫比乌斯环",
        "desc": "几名大汉正将一个拼命挣扎的少女强行拖上面包车，准备送往地下的非法采血点。少女绝望地呼喊着哥哥的名字，一枚双色莫比乌斯环挂坠在撕扯中从她的脖颈上断裂，滚落到了你的脚边。",
        "options": [
            {
                "text": "冲上前假装被撞倒以阻滞对方动作，趁乱将挂坠死死压在身下",
                "outcomes": [
                    {"give_item": "item_mobius_ring_pendant", "energy": -10, "hunger": 0, "money": -20, "msg": "你的阻滞让少女争取到了几秒钟的挣脱时间。你在倒地时蹭破了皮，承担了药费，但将挂坠攥在了手里。"},
                    {"give_item": "item_mobius_ring_pendant", "energy": -25, "hunger": 0, "money": -50, "msg": "大汉粗暴地将你踢开。你不仅遭到了物理伤害，还被扣除了当日的全勤奖，但死死护住了身下的坠子。"}
                ]
            },
            {
                "text": "退缩在广告牌后，用脚底将其悄悄拨入阴影中，待面包车开走后再捡起",
                "outcomes": [
                    {"give_item": "item_mobius_ring_pendant", "energy": 0, "hunger": 0, "money": 0, "msg": "理智与懦弱交织的自保。你避开了暴力冲突，在车辆驶离后，捡起了这枚沾着灰尘的闭环挂坠。"},
                    {"give_item": None, "energy": -10, "hunger": 0, "money": -30, "msg": "面包车的轮胎碾过了挂坠，将其深深压入了柏油路面的裂缝中。你一无所获，并在阴影中感到阵阵寒意。"}
                ]
            },
            {
                "text": "捡起挂坠追上面包车交还给大汉，以此为筹码索取一笔封口费",
                "outcomes": [
                    {"give_item": None, "energy": 0, "hunger": 0, "money": 150, "msg": "你将他人的悲剧变现。大汉为了避免节外生枝支付了封口费，面包车绝尘而去，你的账户数字增加了。"},
                    {"give_item": None, "energy": 0, "hunger": 0, "money": -25, "msg": "大汉夺回挂坠并对你发出了恶劣的口头威胁。交易失败，你在恐吓中错过了最佳的导诊时段。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "识别出这伙人套牌车的假牌照特征，以报警为要挟勒索一笔现金，并扣下这枚挂坠",
            "outcomes": [
                {"give_item": "item_mobius_ring_pendant", "energy": 0, "hunger": 0, "money": 90, "msg": "精准的信息威慑。大汉扔下封口费匆忙驱车离开，你获取了现金，并将这枚挂坠收入囊中。"},
                {"give_item": "item_mobius_ring_pendant", "energy": -15, "hunger": 0, "money": -35, "msg": "大汉在离去前试图驾车对你进行物理撞击。你在极限闪避中耗损了大量体力并划破了制服，勉强保住了物品。"}
            ]
        }
    }
],
"hospital_3": [
    {
        "id": "ev_hos3_k1",
        "title": "高危的受试者",
        "desc": "算法系统筛选出一名携带重病患儿的女性。她主动要求参与致死率极高的二期毒理测试，以换取高额的买断补偿金。系统风险评估显示其突发心源性猝死的概率极高。",
        "options": [
            {
                "text": "驳回其测试申请，并利用内部权限为其提交最低额度的常规药物救助金申请",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -10, "hunger": 0, "money": -30, "msg": "系统拦截了该受试者进入高危组的流程。你耗费了额外的权限指标，并被扣除了推荐奖励金。"},
                    {"give_wound": None, "karma": 8, "energy": -25, "hunger": 0, "money": -70, "msg": "越权操作触发了系统警报。你未能阻止其进入测试，并因干预流程被处以罚款。"}
                ]
            },
            {
                "text": "将其档案标记为数据源异常，交由其他区域的招募员进行处理",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "档案被重新分配至排队序列。你规避了直接决定其生死的环节，保持了数据的正常流转。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 40, "msg": "其他招募员迅速接手并完成了签约。你获取了少量的线索流转分成，测试按计划进行。"}
                ]
            },
            {
                "text": "无视系统风险警告，直接通过审核并将其编入最高危的测试实验组",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 190, "msg": "极度配合的样本极大提升了项目进度。招募指标达成，财务系统自动下发了高额的风险促成提成。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 50, "msg": "受试者在首轮注射后出现生理衰竭。测试被迫暂停，你仅获得了基础的签约手续费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读取数据库底层的风控红线，将其信息拆分录入两个低风险对照组以骗取双份底薪补偿",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 140, "msg": "数据拆分使得该受试者获取了相对安全的测试环境及双倍补偿。你截留了部分底薪，完成了利益置换。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 170, "msg": "拆分操作导致系统数据冗余被发现。你以系统漏洞为由索取了修复费，但受试者依然被划入了高危组。"}
            ]
        }
    },
    {
        "id": "ev_hos3_k2",
        "title": "逃逸的样本",
        "desc": "监控画面显示一名受试者在深夜突破了隔离区的电子锁。该受试者因药物反应出现大面积皮下出血，正试图从通风管道爬向外部街道。规章要求立即呼叫安保进行强制回收。",
        "options": [
            {
                "text": "侵入通风管道的控制中枢，暂时关闭排风扇叶为其提供无障碍通道",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -12, "hunger": 0, "money": -25, "msg": "排风系统关闭降低了其逃离难度。你消耗了精力进行痕迹擦除，并因监控区域失责被扣减了补贴。"},
                    {"give_wound": None, "karma": 8, "energy": -25, "hunger": 0, "money": -65, "msg": "控制中枢的异常触发了次级警报。安保在出口处完成了拦截，你面临了防范不力的资金惩罚。"}
                ]
            },
            {
                "text": "切断自己监控台的电源，记录为设备故障未能及时发现异常",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "物理断电切断了你的责任链条。该受试者的后续去向不明，你返回了常规的监测工作。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 35, "msg": "备用监控依然记录了逃逸过程。你因设备维护不善受到警告，获取了少量数据补录费。"}
                ]
            },
            {
                "text": "按下全区锁定警报，并引导重装安保人员前往通风口进行拦截",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 180, "msg": "高效的响应避免了项目资产流失。受试者被重新投入观察舱，主管对你的执行力下发了奖金。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 45, "msg": "拦截过程中受试者发生了坠落导致伤残。项目组支出了额外的医疗维护费，你的奖金被大幅削减。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读取安保队长的巡逻盲区时刻表，向受试者终端发送一条最优撤离路线图",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 120, "msg": "信息传输确保了其成功脱离。你将该样本的数据标记为损耗，并从资产核销预算中提取了平账资金。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 150, "msg": "受试者未能理解路线图而被捕获。你通过伪造网络攻击日志获取了安全排查费，掩盖了传输行为。"}
            ]
        }
    },
    {
        "id": "ev_hos3_p1",
        "title": "虚构的报告",
        "desc": "制药方要求在今晚之前，对本批次受试者的肝功能衰竭数据进行统计学平滑处理。只有将严重不良反应率控制在容许阈值内，临床试验才能进入下一阶段。",
        "options": [
            {
                "text": "建立复杂的数据清洗模型，逐条修改指标以确保逻辑闭环",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -15, "hunger": 0, "money": -20, "msg": "逻辑自洽的数据集通过了审查算法。你对医药数据的造假机制有了深度理解，但脑力消耗严重。"},
                    {"give_wound": None, "prof": 20, "energy": -30, "hunger": 0, "money": -60, "msg": "繁杂的修改导致变量间出现矛盾。你在返工中耗尽了体力，因交付延期被扣除了部分项目定金。"}
                ]
            },
            {
                "text": "调用现成的标准平滑脚本，对整体数据方差进行统一压缩",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "粗糙的脚本勉强抹平了异常峰值。你熟悉了自动化造假的流程。"},
                    {"give_wound": None, "prof": -10, "energy": 0, "hunger": -20, "money": 0, "msg": "统一压缩使得数据集呈现出极度不自然的正态分布。你被要求重新收集数据，饥饿感逐渐增加。"}
                ]
            },
            {
                "text": "直接删除超出阈值的极端样本数据，提交精简后的报告",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 170, "msg": "暴力的截断是最快的处理方式。报告顺利交付制药方，你赚取了高额的效率奖金。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 40, "msg": "样本量的锐减引起了初步怀疑。你提供了伪造的样本退出声明才平息事态，仅拿到少量报酬。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "洞悉审查算法对特定离群值的容忍度，在边缘区间精准填补伪造数据",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 140, "msg": "精准的伪造完美规避了机审与人审。项目的推进为你带来了顶格的分红，操作熟练度大幅上升。"},
                {"give_wound": None, "prof": 0, "energy": -25, "hunger": 0, "money": 30, "msg": "算法在最新版本中下调了容忍度。你强行植入木马篡改算法配置文件才得以通过，耗费了极大心力。"}
            ]
        }
    },
    {
        "id": "ev_hos3_p2",
        "title": "边缘筛查",
        "desc": "你需要在百万级的城市流浪人口数据库中，筛选出一百名没有任何社会关系、失踪也无需登记的绝对干净样本。常规的检索无法达到这一精度。",
        "options": [
            {
                "text": "编写多维度的交叉比对爬虫，深度抓取民政与通讯记录的空白节点",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -12, "hunger": 0, "money": -25, "msg": "交叉比对找出了完美的边缘人群。你的数据检索能力发生质变，但付出了长时间算力监控的代价。"},
                    {"give_wound": None, "prof": 20, "energy": -25, "hunger": 0, "money": -55, "msg": "爬虫触发了民政系统的访问限制。你花费了资金购买海外代理节点，在疲惫中完成了剩余的筛选。"}
                ]
            },
            {
                "text": "利用诸如孤儿或债务逾期等单一标签进行宽泛的布尔检索",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "粗略的检索提供了一份合格率勉强达标的名单。你借此熟悉了基础的数据库操作。"},
                    {"give_wound": None, "prof": -10, "energy": -15, "hunger": 0, "money": 0, "msg": "名单中混入了大量具有潜在社会联系的个体。你不得不进行二次人工核查，消耗了额外的精力。"}
                ]
            },
            {
                "text": "向暗网的数据掮客支付费用，直接购买现成的人口贩卖底层名单",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 160, "msg": "金钱交易省去了所有的技术流程。你将名单转交给项目组，获取了丰厚的招募佣金。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 45, "msg": "掮客提供的数据存在高度重复。你在剔除无效信息后仅完成了半数指标，收益被大幅削减。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "利用黑客手段绕过民政系统的只读权限，直接提取注销户口的缓存名册",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 130, "msg": "物理意义上不存在的样本被成功提取。主管对这一批绝对干净的耗材极为满意，下发了保密津贴。"},
                {"give_wound": None, "prof": 0, "energy": -30, "hunger": 0, "money": 40, "msg": "提取操作引发了系统的警报。你在断网状态下进行了紧急的数据抹除，心力损耗严重，仅拿到基础报酬。"}
            ]
        }
    },
    {
        "id": "ev_hos3_w1",
        "title": "剧烈排异",
        "desc": "一名受试者在注射新型试剂后突发急性过敏性休克。项目主管拒绝呼叫急救中心，指令你立刻为其注射超剂量的强效抑制剂以掩盖症状，继续维持生命体征数据。",
        "options": [
            {
                "text": "退至配药室，以寻找抑制剂为由拖延执行时间",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 35, "msg": "拖延导致受试者进入了不可逆的休克。你获取了整理现场的清洁费，规避了直接参与的风险。"},
                    {"give_wound": "w_eq_somatization_disorder", "energy": 0, "hunger": 0, "money": 15, "msg": "对休克过程的旁观引发了深层的躯体化反应。你感到持续的反胃，获取了少量的补偿。"}
                ]
            },
            {
                "text": "抽取抑制剂，按照指令准确推入受试者的静脉留置针",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 95, "msg": "超剂量抑制剂强行压制了外在症状。数据平稳录入，你获取了执行高危操作的奖金。"},
                    {"give_wound": "w_eq_somatization_disorder", "energy": 0, "hunger": 0, "money": 0, "msg": "违背医疗常识的操作打破了认知平衡。你在注射后出现了游走性的神经痛。"}
                ]
            },
            {
                "text": "向主管索要高昂的医疗事故风险剥离金，随后快速执行注射指令",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 210, "msg": "利益交换达成了共识。资金到账后你完成了注射，受试者的体征数据被成功伪造维持。"},
                    {"give_wound": "w_eq_somatization_disorder", "energy": 0, "hunger": 0, "money": -30, "msg": "受试者对抑制剂产生了更为剧烈的抽搐反应。你在按压对方时被针头划伤，承担了药费并陷入了重度神经衰弱。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读取主管害怕试剂配方泄漏的心理，以保密为筹码索要巨额封口费",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 180, "msg": "心理施压迫使主管支付了封口费。你利用备用药剂进行了物理降温干预，受试者体征勉强恢复。"},
                {"give_wound": "w_eq_somatization_disorder", "energy": 0, "hunger": 0, "money": 30, "msg": "主管支付了费用但也对你发出了人身威胁。长期的心理高压与反胃感同时袭来，你仅获得了少量资金。"}
            ]
        }
    },
    {
        "id": "ev_hos3_w2",
        "title": "强制采血",
        "desc": "在密闭的采血室内，一名受试者因幽闭恐惧及持续的物理疼痛情绪失控。其手持一块破碎的玻璃器皿，拒绝配合每日必须的脑脊液提取操作。",
        "options": [
            {
                "text": "退出采血室并锁死气密门，等待安保人员携带防暴器械接管",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 40, "msg": "安保介入平息了事件。你未能按时获取样本，仅拿到了基础的待命薪资。"},
                    {"give_wound": "w_health_immune_suppression", "energy": 0, "hunger": 0, "money": 10, "msg": "在密闭环境中的短暂对峙引发了极度应激。你的免疫屏障开始出现抑制反应，伴有低热。"}
                ]
            },
            {
                "text": "穿戴重型防刺服，利用防暴毯进行物理压制",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 90, "msg": "物理压制确保了采样的顺利进行。你将样本送入冷库，获取了危险操作补贴。"},
                    {"give_wound": "w_health_immune_suppression", "energy": 0, "hunger": 0, "money": 0, "msg": "厚重的防护服与剧烈对抗导致了机体的严重虚脱。深层肌肉酸痛伴随而来，免疫力显著下降。"}
                ]
            },
            {
                "text": "启动采血室的高压电击地板，强行瘫痪其行动能力以完成采样",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 190, "msg": "极端的武力手段瞬间解除了威胁。脑脊液被准时提取，主管对你的果断执行力给予了高额奖金。"},
                    {"give_wound": "w_health_immune_suppression", "energy": 0, "hunger": 0, "money": -40, "msg": "电击强度的误判导致受试者出现室颤。你在协助抢救的过程中被感染物划伤，支付了高昂的阻断药物费用。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "感知其对特定频率光源的应激反应，调整室内照明频闪使其产生生理性眩晕",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 170, "msg": "环境干预使其丧失了抵抗能力。你兵不血刃地完成了脑脊液提取，获取了效率奖金。"},
                {"give_wound": "w_health_immune_suppression", "energy": 0, "hunger": 0, "money": 25, "msg": "频闪同样对你的神经中枢造成了压迫。你在眩晕中完成了采样，伴随着生理机能的病理性衰退。"}
            ]
        }
    },
    {
        "id": "ev_hos3_i1",
        "title": "剥离的信物",
        "desc": "在接收一批被地下钱庄强行抵债送入高危组的“临床耗材”时，一名被注射了镇静剂的年轻女孩死死攥着一枚半块的铜币坠。在被推入强制消毒舱的瞬间，她无意识地呢喃着哥哥会循着硬币找来，而这枚信物滑落在了刺鼻的消毒废液槽边缘。",
        "options": [
            {
                "text": "蹲在废液槽旁，将手伸入具有强腐蚀性的消毒液中进行捞取",
                "outcomes": [
                    {"give_item": "item_half_coin_pendant", "energy": -10, "hunger": 0, "money": -15, "msg": "物理腐蚀引发了表皮的刺痛感。你因离岗被系统扣除了部分监控津贴，但成功带出了这枚沉甸甸的信物。"},
                    {"give_item": "item_half_coin_pendant", "energy": -25, "hunger": 0, "money": -50, "msg": "高浓度的消毒液渗透了防护手套。你被迫自费购买了昂贵的烧伤药膏，在生理的剧痛中死死握住了这半枚铜币。"}
                ]
            },
            {
                "text": "使用长柄清洁夹，趁督导员核对名册时迅速将其夹起",
                "outcomes": [
                    {"give_item": "item_half_coin_pendant", "energy": 0, "hunger": 0, "money": 0, "msg": "极其流畅的物理转移。没有引起任何系统的警报，你毫无代价地获取了这件物品。"},
                    {"give_item": None, "energy": -10, "hunger": 0, "money": -30, "msg": "夹具打滑导致物品掉入更深的水道中。你不仅一无所获，还因为拖延了清洁进度被处以罚款。"}
                ]
            },
            {
                "text": "无视这个缺乏临床价值的杂物，专心核对新样本的入库清单",
                "outcomes": [
                    {"give_item": None, "energy": 0, "hunger": 0, "money": 150, "msg": "你摒弃了情感冗余，以极高的效率完成了入库。系统核算了你的工作量，下发了丰厚的计件绩效。"},
                    {"give_item": None, "energy": 0, "hunger": 0, "money": -25, "msg": "样本的生物特征数据与清单存在误差。你在反复核对中错过了休息时间，并承担了数据错漏的罚款。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "感知到督导员对这批非法样本遗留线索的忌惮，主动提议销毁该物品",
            "outcomes": [
                {"give_item": "item_half_coin_pendant", "energy": 0, "hunger": 0, "money": 90, "msg": "提议切中了风险控制的核心。督导员不仅授权你带走物品，还下发了一笔封口性质的清理费。"},
                {"give_item": "item_half_coin_pendant", "energy": -15, "hunger": 0, "money": -35, "msg": "督导员同意你处理，但也因此怀疑你试图收集交易证据。你遭到了一定程度的经济敲打，但最终保留了物品。"}
            ]
        }
    }
],

"charity_1": [
    {
        "id": "ev_char1_k1",
        "title": "寒潮中的兄妹",
        "desc": "气温骤降的深夜，一名患有严重冻疮的少女在救助站外乞求你将她残疾的哥哥安排进供暖室。今晚的床位已经全满，按规定只有持特定凭证的人才能进入内部区域。",
        "options": [
            {
                "text": "让出自己的员工休息室，并自费为他们购买御寒衣物",
                "outcomes": [
                    {"give_wound": None, "karma": 15, "energy": -2, "hunger": 0, "money": -15, "msg": "这对兄妹在休息室度过了寒夜。你支出了个人的生活预算，在走廊的长椅上熬过了一晚。"},
                    {"give_wound": None, "karma": 15, "energy": -4, "hunger": 0, "money": -45, "msg": "站长发现了非正规人员的入宿。你面临了合规罚款，并在寒风中替他们承担了所有责任。"}
                ]
            },
            {
                "text": "打开救助站的避风过道，让他们在不违规的边缘区域避寒",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "过道挡住了最猛烈的寒风。你利用了规则的盲区，没有引起管理层的注意。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 25, "msg": "巡逻的保安将他们驱逐出院子。你向保安支付了香烟以避免上报，获得了部分退回的跑腿费。"}
                ]
            },
            {
                "text": "接受另一名健康流浪者的贿赂，将其带入供暖室而无视这对兄妹",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 130, "msg": "交易完成。流浪者得到了床位，你将现金存入自己的账户，门外的请求逐渐平息。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 25, "msg": "流浪者在进入后拒绝支付全款。你仅拿到了少量的定金，少女依然带着哥哥离开了。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "查阅系统后台，将他们顶替至虚报的死亡人员床位名额中",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 40, "msg": "系统数据的错位提供了合法的庇护所。兄妹得以安置，你在清理遗物时找到了小额现金。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 90, "msg": "虚报名额是站长截留预算的手段。你收到了站长划拨的封口费，床位依旧对兄妹保持封闭。"}
            ]
        }
    },
    {
        "id": "ev_char1_k2",
        "title": "拾荒者的板车",
        "desc": "一名精神失常的拾荒者将装满塑料瓶的板车停在救助通道中央。城管执法车正在靠近，准备将其作为违章占道物进行没收处理。",
        "options": [
            {
                "text": "上前挡在执法车前，协助拾荒者将板车推入救助站后院",
                "outcomes": [
                    {"give_wound": None, "karma": 15, "energy": -2, "hunger": 0, "money": -10, "msg": "你通过物理阻挡拖延了时间。板车被安全转移，你因阻碍执法缴纳了小额的违停罚单。"},
                    {"give_wound": None, "karma": 15, "energy": -3, "hunger": -10, "money": -30, "msg": "城管对你进行了严厉的训诫。你耗费了大量体力推车，并被扣除了当日的勤务补贴。"}
                ]
            },
            {
                "text": "递给城管队员几瓶矿泉水，试图转移其注意力",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "简单的社交手段缓和了局面。执法车驶离了该区域，拾荒者的家当得到了保全。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 20, "msg": "执法人员拒绝了矿泉水并拉走了板车。你在清理现场时收集了散落的废品进行折现。"}
                ]
            },
            {
                "text": "协助执法人员将板车装车，以换取街道办下发的市容清理奖",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 120, "msg": "你履行了维护市容的职责。拾荒者在远处看着板车被带走，你获得了合规的现金奖励。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 35, "msg": "奖励审批流程繁琐。你出卖了劳动力，最终仅获取了极少的清理工本费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "发现板车底部混杂了一件具备回收价值的废弃电器，买下它让其自行离开",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 50, "msg": "平等的交易化解了违章危机。拾荒者推车离开，你将电器转手卖出了较高的价格。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 100, "msg": "拾荒者拿钱后放弃了板车。你将整车废品转卖，未产生任何实质性的人道援助行为。"}
            ]
        }
    },
    {
        "id": "ev_char1_k3",
        "title": "截留的冬衣",
        "desc": "一批社会捐赠的御寒冬衣刚送到救助站。站长助理暗示你拿出一半存入后院的仓库，等冬季过去后按二手衣物倒卖给外地工厂。",
        "options": [
            {
                "text": "拒绝交出钥匙，连夜将所有冬衣发放给立交桥下的流浪人群",
                "outcomes": [
                    {"give_wound": None, "karma": 15, "energy": -2, "hunger": -10, "money": 0, "msg": "冬衣被及时穿在了需要的人身上。你彻夜未眠，体力消耗严重，但完成了物资的真实流转。"},
                    {"give_wound": None, "karma": 15, "energy": -3, "hunger": 0, "money": -40, "msg": "站长助理在次日清点时发现了库存归零。你被处以擅自离岗罚款，并被排挤出了核心工作组。"}
                ]
            },
            {
                "text": "假装听不懂暗示，将物资清单混入正常的每日流转表格中",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "文件程序的合规化阻止了私下的截留。冬衣进入了发放序列，你维持了表面的和平。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 25, "msg": "助理绕过你直接划走了物资。为了安抚你，他在你的名下增加了一笔外勤津贴。"}
                ]
            },
            {
                "text": "配合助理搬运冬衣，并要求分得三成的倒卖利润",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 140, "msg": "你融入了救助站的潜规则。二手市场的资金回流顺利完成，你获取了分账收益。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 30, "msg": "买家以款式陈旧为由大幅压价。利益链条受损，你仅分到了微薄的搬运费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "利用手机录下对话录音，向民政监督热线进行匿名举报",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 60, "msg": "监督部门介入审查。冬衣得到全额发放，你通过匿名渠道获取了线索反馈奖金。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 120, "msg": "举报信被层层截留。站长向你支付了高昂的补偿金以收回录音，物资最终依然被转卖。"}
            ]
        }
    },
    {
        "id": "ev_char1_k4",
        "title": "逃跑的少年",
        "desc": "一个满脸污垢的逃家少年向你借用手机联系家人。救助站严禁外勤人员向身份不明者出借通讯设备，以防被卷入电信诈骗或洗钱追踪。",
        "options": [
            {
                "text": "无视规定将手机递给他，并退后几步留出私人空间",
                "outcomes": [
                    {"give_wound": None, "karma": 15, "energy": -2, "hunger": 0, "money": -15, "msg": "少年接通了电话。系统监测到了异常呼叫记录，你支付了通信罚金，但促成了一次寻亲。"},
                    {"give_wound": None, "karma": 15, "energy": -4, "hunger": 0, "money": -35, "msg": "电话号码涉及敏感监控。你的手机号被暂时冻结，承受了额外的解封费用及时间成本。"}
                ]
            },
            {
                "text": "开启免提模式，由你代为拨号并全程监控通话内容",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "折中的方案兼顾了安全与援助。家属确认了少年的位置，你遵守了基础的安保底线。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 20, "msg": "号码是空号。少年趁你操作手机时窃取了推车上的少量物资，你进行了折损登记。"}
                ]
            },
            {
                "text": "将其控制并移交至站内的审查室，获取流浪人口登记费",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 110, "msg": "你执行了最冷酷的收容程序。少年在审查室进行身份核验，你获取了登记名额的提成。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 35, "msg": "少年在押送途中剧烈反抗并逃离。你仅拿到了发现无身份人员的基础线索费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "核对号码簿，发现这属于某个失踪人口悬赏通告上的联系方式",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 80, "msg": "信息匹配成功。家属迅速抵达并支付了悬赏金，少年结束了流浪状态。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 140, "msg": "悬赏发布者是追踪他的高利贷人员。你隐瞒了少年的位置并获取了对方提供的信息费。"}
            ]
        }
    },
    {
        "id": "ev_char1_w1",
        "title": "桥洞下的积水",
        "desc": "暴雨导致城中村下穿桥洞严重积水。几名流浪老人试图在齐腰深的泥水中抢救他们被浸泡的全部家当，随时有被卷入排水口的风险。",
        "options": [
            {
                "text": "利用防护栏上的尼龙绳，在岸边协助拖拽漂浮的编织袋",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 25, "msg": "物理拉扯保全了部分物资。你未直接涉水，获得了抢险登记的基础补贴。"},
                    {"give_wound": "w_health_strain", "energy": 0, "hunger": 0, "money": 15, "msg": "湿水的编织袋质量超出了预计。拖拽动作导致肩背部深层肌纤维发生劳损性撕裂。"}
                ]
            },
            {
                "text": "涉入积水中，将老人逐一背离危险区域",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 50, "msg": "你完成了人员的转移。社区街道办对此次援助下发了专项现金奖励。"},
                    {"give_wound": "w_health_strain", "energy": 0, "hunger": 0, "money": 0, "msg": "水下暗流带来的阻力极大。在负重行进中，你的腰部核心肌群出现了严重的痉挛。"}
                ]
            },
            {
                "text": "潜入浑浊的积水底部，试图捞起被冲走的现金铁盒以索取报酬",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 120, "msg": "高风险的潜水得到了高额回报。你捞回了铁盒，并合理抽取了其中的部分现金作为佣金。"},
                    {"give_wound": "w_health_strain", "energy": 0, "hunger": 0, "money": -15, "msg": "水下的废弃杂物缠住了肢体。在强行挣脱的过程中，你的四肢肌肉遭遇了严重的挫伤。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "找到市政排水阀的手动控制端，利用杠杆强行开启泄洪闸",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 80, "msg": "积水水位迅速下降。你解除了区域性危机，获得了市政工程部门下发的抢险奖励。"},
                {"give_wound": "w_health_strain", "energy": 0, "hunger": 0, "money": 20, "msg": "生锈的闸门阀轮发生了反弹。你在压制阀轮时手臂受到猛烈冲击，肌膜出现了损伤。"}
            ]
        }
    },
    {
        "id": "ev_char1_w2",
        "title": "冰冷的现场",
        "desc": "在例行巡街时，你在绿化带深处发现了一名因低温失去生命体征的流浪者。按规定你必须在原地看守现场直到法医抵达，周围逐渐聚集起举着手机拍照的围观者。",
        "options": [
            {
                "text": "保持静立，不对围观者的拍摄行为进行干预",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 20, "msg": "法医抵达并完成了交接。你执行了基础的看守流程，获取了常规工时费。"},
                    {"give_wound": "w_eq_compassion_fatigue", "energy": 0, "hunger": 0, "money": 10, "msg": "面对围观者的冷漠，你没有采取行动。情感中枢在麻木的注视中产生了不可逆的钝化。"}
                ]
            },
            {
                "text": "高声喝止拍照行为，并驱散靠近的无关人员",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 45, "msg": "你维持了死者最后的尊严。现场秩序良好，你获取了维持秩序的额外津贴。"},
                    {"give_wound": "w_eq_compassion_fatigue", "energy": 0, "hunger": 0, "money": 0, "msg": "驱散人群引发了持续的言语冲突。高强度的情绪输出让你陷入了深度的共情耗竭。"}
                ]
            },
            {
                "text": "在法医抵达前搜查死者的口袋，拿走未被登记的随身物品",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 110, "msg": "你获取了额外的物质利益。在法医接手前，现场的微小变动未被察觉。"},
                    {"give_wound": "w_eq_compassion_fatigue", "energy": 0, "hunger": 0, "money": -20, "msg": "搜查行为被监控探头记录。你遭到罚款，并在执行这一举动后陷入了长期的心理空虚。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "探查到其微弱的颈动脉搏动，立即展开高强度的徒手心肺复苏",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 90, "msg": "复苏操作维持了脑部供血。急救车接管了患者，你获得了挽救生命的医疗表彰金。"},
                {"give_wound": "w_eq_compassion_fatigue", "energy": 0, "hunger": 0, "money": 15, "msg": "抢救最终未能挽回生命体征。直接面对死亡的无力感让你的神经递质代谢陷入了失代偿状态。"}
            ]
        }
    },
    {
        "id": "ev_char1_i1",
        "title": "暗巷的拆散",
        "desc": "在城中村的暗巷进行摸排时，你撞见几名高利贷打手正试图将一对年幼的流浪兄妹强行拖上面包车抵债。哥哥死死抱住车门抗拒，在暴力的撕扯中，他脖子上的一枚玉石平安扣碎裂，半枚残玉掉落在泥水中。",
        "options": [
            {
                "text": "直接冲上前，利用身体将打手与兄妹强行隔开",
                "outcomes": [
                    {"give_item": "item_broken_peace_buckle", "energy": -2, "hunger": -5, "money": 0, "msg": "你的物理介入与大声呼救惊动了周边的居民。打手被迫放弃目标驱车离开，兄妹得以逃离，你从泥水中捡起了这半枚残玉。"},
                    {"give_item": "item_broken_peace_buckle", "energy": -5, "hunger": -10, "money": -25, "msg": "你遭到了打手的暴力殴打。路人的聚集最终让打手撤退，兄妹获救，但你衣物破损并耗费了大量体力，在喘息中将残玉收入口袋。"}
                ]
            },
            {
                "text": "拿出救助站的工作终端，高声宣告正在进行政府联网录像",
                "outcomes": [
                    {"give_item": "item_broken_peace_buckle", "energy": 0, "hunger": 0, "money": 0, "msg": "官方设备的记录行为起到了威慑作用。打手迅速松手离开，你掩护兄妹安全撤离，并顺畅地拾起了地上的残玉。"},
                    {"give_item": None, "energy": -3, "hunger": 0, "money": -15, "msg": "打手一把打飞了你的终端设备。他们在警报响起前将兄妹强行塞进车内带走，残玉在轮胎的碾压下彻底粉碎，你还需自费维修设备。"}
                ]
            },
            {
                "text": "避开冲突中心，趁乱捡起打手在推搡中掉落的厚实钱包",
                "outcomes": [
                    {"give_item": None, "energy": 0, "hunger": 0, "money": 160, "msg": "你对眼前的悲剧保持了客观的冷漠。打手带走了兄妹，而你获得了这笔意外的现金收入。"},
                    {"give_item": None, "energy": 0, "hunger": 0, "money": -20, "msg": "你试图拾取钱包的动作被退回的打手发现。你遭到了言语恐吓并被推倒，不仅未能获利，还丢失了随身的零钱。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "感知到打手头目对跨区作案的极度恐慌，报出该辖区治安大队长的名字进行敲诈",
            "outcomes": [
                {"give_item": "item_broken_peace_buckle", "energy": 0, "hunger": 0, "money": 120, "msg": "精准的信息威慑击溃了对方的心理防线。打手不仅放走了兄妹，还留下了一笔封口费，你将现金与残玉一并收起。"},
                {"give_item": "item_broken_peace_buckle", "energy": -4, "hunger": 0, "money": -15, "msg": "头目在恐慌中命令手下放弃目标，但撤离时故意驱车将污水溅了你一身。兄妹成功逃脱，你拿到了残玉，但承担了制服的清洗费用。"}
            ]
        }
    }
],

"charity_1": [
    {
        "id": "ev_char1_k1",
        "title": "寒潮中的兄妹",
        "desc": "气温骤降的深夜，一名患有严重冻疮的少女在救助站外乞求你将她残疾的哥哥安排进供暖室。今晚的床位已经全满，按规定只有持特定凭证的登记人员才能进入内部区域。",
        "options": [
            {
                "text": "让出自己的员工休息室，并自掏腰包为他们购买热食",
                "outcomes": [
                    {"give_wound": None, "karma": 15, "energy": -2, "hunger": 0, "money": -15, "msg": "这对兄妹在休息室度过了寒夜。你支出了个人的生活预算，在走廊的长椅上熬过了一晚。"},
                    {"give_wound": None, "karma": 15, "energy": -4, "hunger": 0, "money": -45, "msg": "站长发现了非正规人员的入宿。你面临了合规罚款，并被扣除了本月的全勤奖金。"}
                ]
            },
            {
                "text": "打开救助站的避风过道，让他们在不违规的边缘区域避寒",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "过道挡住了最猛烈的寒风。你利用了规则的盲区，没有引起管理层的注意。"},
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": -25, "msg": "巡逻的保安发现了他们。你向保安支付了购买香烟的资金以避免上报，获得了口头警告。"}
                ]
            },
            {
                "text": "无视规定，直接利用自己的门禁卡将他们放进备用储藏室",
                "outcomes": [
                    {"give_wound": None, "karma": 10, "energy": -3, "hunger": 0, "money": -10, "msg": "你通过违规操作提供了庇护。承担了私开储藏室的损耗费，但他们得以免受冻寒。"},
                    {"give_wound": None, "karma": 10, "energy": -5, "hunger": 0, "money": -30, "msg": "储藏室的警报器被触发。你在慌乱中掩盖了监控探头，支付了系统重置费用。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "查阅系统后台，将他们顶替至虚报的死亡人员床位名额中",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 30, "msg": "系统数据的错位提供了合法的庇护所。兄妹得以安置，你在清理对应遗物时找到了小额现金。"},
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": -20, "msg": "虚报名额是站长截留预算的手段。你上缴了部分资金作为封口费，才将此事平息。"}
            ]
        }
    },
    {
        "id": "ev_char1_k2",
        "title": "冻僵的弃婴",
        "desc": "清晨的垃圾桶旁，一个弃婴被冻得嘴唇发紫。襁褓里塞着几百块现金和一张写着绝望字句的纸条。按照流程，必须等待专职医护人员到场处理。",
        "options": [
            {
                "text": "脱下自己的棉服包裹婴儿，立刻抱往附近的急救中心",
                "outcomes": [
                    {"give_wound": None, "karma": 15, "energy": -2, "hunger": -10, "money": -10, "msg": "婴儿脱离了生命危险。你垫付了挂号费，在寒风中失去了保温层。"},
                    {"give_wound": None, "karma": 15, "energy": -5, "hunger": -10, "money": -40, "msg": "医院拒绝无监护人签字的免费收治。你自费缴纳了急救费用，并因受凉产生了医疗支出。"}
                ]
            },
            {
                "text": "将婴儿抱回值班室取暖，并将现金如数上交财务处",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "婴儿的体温逐渐恢复。你执行了合规的救助流程，未产生额外开支。"},
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": -20, "msg": "财务处以来源不明为由没收了现金，并以操作不合规扣减了你的值班费。"}
                ]
            },
            {
                "text": "用保温毯裹住婴儿，将现金偷偷塞进婴儿的贴身衣物内侧",
                "outcomes": [
                    {"give_wound": None, "karma": 10, "energy": -3, "hunger": 0, "money": -5, "msg": "婴儿带着这笔微薄的生存资金被移交给了当地派出所。你承担了购买保温毯的开销。"},
                    {"give_wound": None, "karma": 10, "energy": -5, "hunger": 0, "money": -25, "msg": "塞钱的动作被院方的监控记录。你被认定为试图私吞，遭到了经济处罚。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "看到纸条背面的高利贷催收章，利用自己的渠道隐匿婴儿的入院信息",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 25, "msg": "你切断了催收人员的追踪线索。婴儿安全入院，你收到了匿名公益组织的小额转账。"},
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": -15, "msg": "隐匿信息的行为引起了院方怀疑。你花费了资金伪造档案才将事情平息。"}
            ]
        }
    },
    {
        "id": "ev_char1_k3",
        "title": "变质的营养餐",
        "desc": "供应商送来的一批儿童营养餐散发出微弱的酸腐味。院长示意你不要声张，直接混在热汤里发给孩子们，并许诺给予你个人现金回扣。",
        "options": [
            {
                "text": "将酸腐的食物全部倒入泔水桶，自费购买廉价饼干分发",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -2, "hunger": 0, "money": -15, "msg": "孩子们吃到了安全的食物。你承担了饼干的开销，保持了沉默。"},
                    {"give_wound": None, "karma": 8, "energy": -4, "hunger": 0, "money": -40, "msg": "院长发现了大批食物被倒掉。你不仅垫付了饼干钱，还被要求赔偿这批营养餐的损失。"}
                ]
            },
            {
                "text": "挑出变质最严重的部分扔掉，剩余的继续分发",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "大部分儿童没有出现明显的不适。你维持了微弱的平衡。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 20, "msg": "少数儿童依然出现了腹泻。你作为分发者收取了院长给的封口费，承担了部分管理责任。"}
                ]
            },
            {
                "text": "闭上眼睛将食物全部分发，随后去院长办公室领取回扣",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 50, "msg": "利益链条顺利运转。你获取了回扣资金，出现不良反应的儿童被统一送往了医务室。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 15, "msg": "供应商提供的回扣被院长抽走了大半。你仅分到了少量的残羹冷炙。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "查出供应商的卫生检查漏洞，以此勒索其更换新批次并支付赔偿",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 45, "msg": "供应商为避免曝光连夜更换了合格的食物。你截留了对方支付的赔偿金，化解了危机。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 65, "msg": "供应商拒绝更换，并向院长举报了你的勒索行为。你收下了供应商塞来的封口费停止了追究。"}
            ]
        }
    },
    {
        "id": "ev_char1_k4",
        "title": "领养的黑幕",
        "desc": "一对衣着光鲜的海外夫妇来挑选领养儿童。你在整理档案时，瞥见中介递给院长的体检指标文件中，带有境外器官移植机构的隐秘水印。",
        "options": [
            {
                "text": "偷偷抽出几名健康儿童的体检报告，声称数据在迁移中遗失",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -3, "hunger": 0, "money": -15, "msg": "健康儿童被暂时移出挑选名单。你缴纳了数据遗失的行政罚款，延缓了进程。"},
                    {"give_wound": None, "karma": 8, "energy": -5, "hunger": 0, "money": -40, "msg": "院长勒令你自费带儿童重新体检补齐数据。你支付了体检费用，并在重压下完成了任务。"}
                ]
            },
            {
                "text": "暗示儿童们在面试时故意表现出智力缺陷或攻击性",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "面试效果极差。这对夫妇放弃了领养，你未留下任何直接干预的证据。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 25, "msg": "中介看穿了儿童的伪装。你被院方警告，并收取了中介为了息事宁人递来的红包。"}
                ]
            },
            {
                "text": "整理出最符合指标的儿童资料，迅速促成这笔高昂的领养交易",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 55, "msg": "交易顺利完成。院长获取了巨额赞助，并为你下发了丰厚的档案整理提成。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 20, "msg": "交易资金因跨国转账被临时冻结。你只拿到了微薄的基础跑腿费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "截取中介的往来邮件，将交易记录发送给国际反拐组织的监控邮箱",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 40, "msg": "反拐组织介入终止了这起领养。你通过匿名渠道获取了线索反馈奖金。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 70, "msg": "邮件被中介的防火墙拦截。你以此要挟中介，获取了一笔现金后移交了数据。"}
            ]
        }
    },
    {
        "id": "ev_char1_w1",
        "title": "失控的剪刀",
        "desc": "在手工课上，一名患有重度狂躁症的大龄孤儿情绪失控，抓起桌上的尖锐剪刀开始向周围的幼儿盲目挥舞。",
        "options": [
            {
                "text": "抓起厚重的画板退至安全距离，试图在远处进行格挡",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 15, "msg": "你规避了正面冲突。安保人员赶到制服了该孤儿，你获取了维持现场秩序的基础津贴。"},
                    {"give_wound": "w_health_1", "energy": 0, "hunger": 0, "money": -10, "msg": "画板未能完全挡住投掷物。剪刀划破了你的手背，留下一道裂伤，你缴纳了包扎费用。"}
                ]
            },
            {
                "text": "举起木椅，试图将其逼入教室的角落以限制活动空间",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 35, "msg": "物理压制起到了作用。幼儿得以疏散，你获取了见义勇为的现金奖励。"},
                    {"give_wound": "w_health_1", "energy": 0, "hunger": 0, "money": 0, "msg": "孤儿在挣扎中推翻了椅子。你摔倒在碎裂的文具中，前臂被严重割伤。"}
                ]
            },
            {
                "text": "直接扑上前夺下剪刀，用躯干将幼儿护在身下",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 60, "msg": "极端的物理介入解除了威胁。你保护了所有人，院长为你下发了高额的危机处理奖金。"},
                    {"give_wound": "w_health_1", "energy": 0, "hunger": 0, "money": -15, "msg": "锋利的剪刀扎入了你的手臂。血液浸透了衣袖，你不仅受了创伤，还被要求赔偿损坏的教学用具。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "察觉其失控源于窗外反射的强光，迅速拉下窗帘让室内陷入黑暗",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 45, "msg": "光线刺激消失后，孤儿迅速平静下来。你兵不血刃地化解了危机，并捡到了地上散落的零钱。"},
                {"give_wound": "w_health_1", "energy": 0, "hunger": 0, "money": -10, "msg": "黑暗引发了其他幼儿的恐慌踩踏。你在混乱中被锐器划伤，仅获取了少量安抚补贴。"}
            ]
        }
    },
    {
        "id": "ev_char1_w2",
        "title": "崩溃的夜班",
        "desc": "流感季导致院内大批儿童高烧。你已连续三十六小时未合眼，独自在几个布满呕吐物和排泄物的病房里来回奔波。",
        "options": [
            {
                "text": "坐在走廊地上，戴上口罩仅处理最紧急的喂药需求",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 20, "msg": "你通过降低服务质量保留了体力。夜班结束，你领取了常规的加班费。"},
                    {"give_wound": "w_eq_compassion_fatigue", "energy": 0, "hunger": 0, "money": -15, "msg": "忽视排泄物加剧了病房的恶劣环境。长期的压抑让你陷入了深层的情感麻木，并被扣除了薪水。"}
                ]
            },
            {
                "text": "机械地清理所有病床，封闭自己的感官认知",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 40, "msg": "物理清理任务按时完成。你以极高的工作强度换取了额外的全勤奖金。"},
                    {"give_wound": "w_eq_compassion_fatigue", "energy": 0, "hunger": 0, "money": 0, "msg": "封闭感官引发了心理防御机制的反噬。你失去了对外界的正常反馈，在麻木中完成了工作。"}
                ]
            },
            {
                "text": "强打精神，挨个高强度安抚每一名哭闹的儿童直到天亮",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 70, "msg": "高强度的安抚稳定了病房的情绪。你耗尽了心血，获取了社会捐赠资金中的专项护理奖金。"},
                    {"give_wound": "w_eq_compassion_fatigue", "energy": 0, "hunger": 0, "money": -20, "msg": "超负荷的共情彻底击穿了你的心理防线。你在天亮时失去了对周围刺激的反应，并承担了点滴错漏的罚款。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "发现院长办公室囤积着捐赠的特效退烧药，砸开门锁直接分配给儿童",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 50, "msg": "药物迅速压制了高烧。你截留了部分药物用于变现，平息了病房的混乱。"},
                {"give_wound": "w_eq_compassion_fatigue", "energy": 0, "hunger": 0, "money": -15, "msg": "破坏门锁的行为被监控拍下。你被强制要求赔偿高昂的修理费，深层的道德冲突导致了严重的情感耗竭。"}
            ]
        }
    },
    {
        "id": "ev_char1_i1",
        "title": "铁栏外的等候",
        "desc": "每天下午，都有一个穿着破旧校服的男孩隔着铁栏杆，呆呆地望着院内一名患有先天疾病的小女孩。今天男孩没有出现，但在铁栏下方的泥土里，半埋着一张被撕去一半的蜡笔画。",
        "options": [
            {
                "text": "跪在泥地中，使用树枝小心翼翼地将其完整挖出",
                "outcomes": [
                    {"give_item": "item_half_crayon_drawing", "energy": -2, "hunger": 0, "money": -10, "msg": "物理挖掘保全了画纸的结构。你消耗了休息时间，被扣除了少许离岗费，但获得了这半张画纸。"},
                    {"give_item": "item_half_crayon_drawing", "energy": -4, "hunger": 0, "money": -30, "msg": "挖掘过程中弄脏了院方统一定制的制服。你缴纳了清洗罚款并消耗了体力，最终将画纸收进口袋。"}
                ]
            },
            {
                "text": "使用扫帚，隔着铁栏杆将其强行勾进院内",
                "outcomes": [
                    {"give_item": "item_half_crayon_drawing", "energy": 0, "hunger": 0, "money": 0, "msg": "操作迅速且未引起注意。你平稳地获取了画纸，未产生任何资源损耗。"},
                    {"give_item": None, "energy": -2, "hunger": 0, "money": -15, "msg": "扫帚划破了画纸的边缘。你未能获取物品，并因破坏环境卫生被罚款。"}
                ]
            },
            {
                "text": "将其视作垃圾直接扫入簸箕，并把旁边的几个空饮料瓶拿去废品站",
                "outcomes": [
                    {"give_item": None, "energy": 0, "hunger": 0, "money": 35, "msg": "你摒弃了不必要的干预。废品变现为你带来了实打实的现金收益。"},
                    {"give_item": None, "energy": 0, "hunger": 0, "money": -15, "msg": "废品站拒收了这些破损的瓶子。你消耗了搬运的时间，一无所获。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读出画纸上留下的暗号，在不远处的砖缝里找到了男孩留给妹妹的生活费",
            "outcomes": [
                {"give_item": "item_half_crayon_drawing", "energy": 0, "hunger": 0, "money": 40, "msg": "你获取了这半张画纸，把生活费交给了妹妹，妹妹强行塞给你部分现金作为感谢费。"},
                {"give_item": "item_half_crayon_drawing", "energy": -2, "hunger": 0, "money": -10, "msg": "砖缝里藏有防盗的图钉。你在伸手时被刺伤，支付了创可贴的费用，最终拿到了画纸。"}
            ]
        }
    }
],


"charity_1": [
    {
        "id": "ev_char1_k1",
        "title": "寒潮中的兄妹",
        "desc": "气温骤降的深夜，一名患有严重冻疮的少女在救助站外乞求你将她残疾的哥哥安排进供暖室。今晚的床位已经全满，按规定只有持特定凭证的登记人员才能进入内部区域。",
        "options": [
            {
                "text": "让出自己的员工休息室，并自掏腰包为他们购买热食",
                "outcomes": [
                    {"give_wound": None, "karma": 15, "energy": -2, "hunger": 0, "money": -15, "msg": "这对兄妹在休息室度过了寒夜。你支出了个人的生活预算，在走廊的长椅上熬过了一晚。"},
                    {"give_wound": None, "karma": 15, "energy": -4, "hunger": 0, "money": -45, "msg": "站长发现了非正规人员的入宿。你面临了合规罚款，并被扣除了本月的全勤奖金。"}
                ]
            },
            {
                "text": "打开救助站的避风过道，让他们在不违规的边缘区域避寒",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "过道挡住了最猛烈的寒风。你利用了规则的盲区，没有引起管理层的注意。"},
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": -25, "msg": "巡逻的保安发现了他们。你向保安支付了购买香烟的资金以避免上报，获得了口头警告。"}
                ]
            },
            {
                "text": "无视规定，直接利用自己的门禁卡将他们放进备用储藏室",
                "outcomes": [
                    {"give_wound": None, "karma": 10, "energy": -3, "hunger": 0, "money": -10, "msg": "你通过违规操作提供了庇护。承担了私开储藏室的损耗费，但他们得以免受冻寒。"},
                    {"give_wound": None, "karma": 10, "energy": -5, "hunger": 0, "money": -30, "msg": "储藏室的警报器被触发。你在慌乱中掩盖了监控探头，支付了系统重置费用。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "查阅系统后台，将他们顶替至虚报的死亡人员床位名额中",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 30, "msg": "系统数据的错位提供了合法的庇护所。兄妹得以安置，你在清理对应遗物时找到了小额现金。"},
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": -20, "msg": "虚报名额是站长截留预算的手段。你上缴了部分资金作为封口费，才将此事平息。"}
            ]
        }
    },
    {
        "id": "ev_char1_k2",
        "title": "冻僵的弃婴",
        "desc": "清晨的垃圾桶旁，一个弃婴被冻得嘴唇发紫。襁褓里塞着几百块现金和一张写着绝望字句的纸条。按照流程，必须等待专职医护人员到场处理。",
        "options": [
            {
                "text": "脱下自己的棉服包裹婴儿，立刻抱往附近的急救中心",
                "outcomes": [
                    {"give_wound": None, "karma": 15, "energy": -2, "hunger": -10, "money": -10, "msg": "婴儿脱离了生命危险。你垫付了挂号费，在寒风中失去了保温层。"},
                    {"give_wound": None, "karma": 15, "energy": -5, "hunger": -10, "money": -40, "msg": "医院拒绝无监护人签字的免费收治。你自费缴纳了急救费用，并因受凉产生了医疗支出。"}
                ]
            },
            {
                "text": "将婴儿抱回值班室取暖，并将现金如数上交财务处",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "婴儿的体温逐渐恢复。你执行了合规的救助流程，未产生额外开支。"},
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": -20, "msg": "财务处以来源不明为由没收了现金，并以操作不合规扣减了你的值班费。"}
                ]
            },
            {
                "text": "用保温毯裹住婴儿，将现金偷偷塞进婴儿的贴身衣物内侧",
                "outcomes": [
                    {"give_wound": None, "karma": 10, "energy": -3, "hunger": 0, "money": -5, "msg": "婴儿带着这笔微薄的生存资金被移交给了当地派出所。你承担了购买保温毯的开销。"},
                    {"give_wound": None, "karma": 10, "energy": -5, "hunger": 0, "money": -25, "msg": "塞钱的动作被院方的监控记录。你被认定为试图私吞，遭到了经济处罚。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "看到纸条背面的高利贷催收章，利用自己的渠道隐匿婴儿的入院信息",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 25, "msg": "你切断了催收人员的追踪线索。婴儿安全入院，你收到了匿名公益组织的小额转账。"},
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": -15, "msg": "隐匿信息的行为引起了院方怀疑。你花费了资金伪造档案才将事情平息。"}
            ]
        }
    },
    {
        "id": "ev_char1_k3",
        "title": "变质的营养餐",
        "desc": "供应商送来的一批儿童营养餐散发出微弱的酸腐味。院长示意你不要声张，直接混在热汤里发给孩子们，并许诺给予你个人现金回扣。",
        "options": [
            {
                "text": "将酸腐的食物全部倒入泔水桶，自费购买廉价饼干分发",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -2, "hunger": 0, "money": -15, "msg": "孩子们吃到了安全的食物。你承担了饼干的开销，保持了沉默。"},
                    {"give_wound": None, "karma": 8, "energy": -4, "hunger": 0, "money": -40, "msg": "院长发现了大批食物被倒掉。你不仅垫付了饼干钱，还被要求赔偿这批营养餐的损失。"}
                ]
            },
            {
                "text": "挑出变质最严重的部分扔掉，剩余的继续分发",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "大部分儿童没有出现明显的不适。你维持了微弱的平衡。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 20, "msg": "少数儿童依然出现了腹泻。你作为分发者收取了院长给的封口费，承担了部分管理责任。"}
                ]
            },
            {
                "text": "闭上眼睛将食物全部分发，随后去院长办公室领取回扣",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 50, "msg": "利益链条顺利运转。你获取了回扣资金，出现不良反应的儿童被统一送往了医务室。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 15, "msg": "供应商提供的回扣被院长抽走了大半。你仅分到了少量的残羹冷炙。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "查出供应商的卫生检查漏洞，以此勒索其更换新批次并支付赔偿",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 45, "msg": "供应商为避免曝光连夜更换了合格的食物。你截留了对方支付的赔偿金，化解了危机。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 65, "msg": "供应商拒绝更换，并向院长举报了你的勒索行为。你收下了供应商塞来的封口费停止了追究。"}
            ]
        }
    },
    {
        "id": "ev_char1_k4",
        "title": "领养的黑幕",
        "desc": "一对衣着光鲜的海外夫妇来挑选领养儿童。你在整理档案时，瞥见中介递给院长的体检指标文件中，带有境外器官移植机构的隐秘水印。",
        "options": [
            {
                "text": "偷偷抽出几名健康儿童的体检报告，声称数据在迁移中遗失",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": -3, "hunger": 0, "money": -15, "msg": "健康儿童被暂时移出挑选名单。你缴纳了数据遗失的行政罚款，延缓了进程。"},
                    {"give_wound": None, "karma": 8, "energy": -5, "hunger": 0, "money": -40, "msg": "院长勒令你自费带儿童重新体检补齐数据。你支付了体检费用，并在重压下完成了任务。"}
                ]
            },
            {
                "text": "暗示儿童们在面试时故意表现出智力缺陷或攻击性",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "面试效果极差。这对夫妇放弃了领养，你未留下任何直接干预的证据。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 25, "msg": "中介看穿了儿童的伪装。你被院方警告，并收取了中介为了息事宁人递来的红包。"}
                ]
            },
            {
                "text": "整理出最符合指标的儿童资料，迅速促成这笔高昂的领养交易",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 55, "msg": "交易顺利完成。院长获取了巨额赞助，并为你下发了丰厚的档案整理提成。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 20, "msg": "交易资金因跨国转账被临时冻结。你只拿到了微薄的基础跑腿费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "截取中介的往来邮件，将交易记录发送给国际反拐组织的监控邮箱",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 40, "msg": "反拐组织介入终止了这起领养。你通过匿名渠道获取了线索反馈奖金。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 70, "msg": "邮件被中介的防火墙拦截。你以此要挟中介，获取了一笔现金后移交了数据。"}
            ]
        }
    },
    {
        "id": "ev_char1_w1",
        "title": "失控的剪刀",
        "desc": "在手工课上，一名患有重度狂躁症的大龄孤儿情绪失控，抓起桌上的尖锐剪刀开始向周围的幼儿盲目挥舞。",
        "options": [
            {
                "text": "抓起厚重的画板退至安全距离，试图在远处进行格挡",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 15, "msg": "你规避了正面冲突。安保人员赶到制服了该孤儿，你获取了维持现场秩序的基础津贴。"},
                    {"give_wound": "w_health_1", "energy": 0, "hunger": 0, "money": -10, "msg": "画板未能完全挡住投掷物。剪刀划破了你的手背，留下一道裂伤，你缴纳了包扎费用。"}
                ]
            },
            {
                "text": "举起木椅，试图将其逼入教室的角落以限制活动空间",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 35, "msg": "物理压制起到了作用。幼儿得以疏散，你获取了见义勇为的现金奖励。"},
                    {"give_wound": "w_health_1", "energy": 0, "hunger": 0, "money": 0, "msg": "孤儿在挣扎中推翻了椅子。你摔倒在碎裂的文具中，前臂被严重割伤。"}
                ]
            },
            {
                "text": "直接扑上前夺下剪刀，用躯干将幼儿护在身下",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 60, "msg": "极端的物理介入解除了威胁。你保护了所有人，院长为你下发了高额的危机处理奖金。"},
                    {"give_wound": "w_health_1", "energy": 0, "hunger": 0, "money": -15, "msg": "锋利的剪刀扎入了你的手臂。血液浸透了衣袖，你不仅受了创伤，还被要求赔偿损坏的教学用具。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "察觉其失控源于窗外反射的强光，迅速拉下窗帘让室内陷入黑暗",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 45, "msg": "光线刺激消失后，孤儿迅速平静下来。你兵不血刃地化解了危机，并捡到了地上散落的零钱。"},
                {"give_wound": "w_health_1", "energy": 0, "hunger": 0, "money": -10, "msg": "黑暗引发了其他幼儿的恐慌踩踏。你在混乱中被锐器划伤，仅获取了少量安抚补贴。"}
            ]
        }
    },
    {
        "id": "ev_char1_w2",
        "title": "崩溃的夜班",
        "desc": "流感季导致院内大批儿童高烧。你已连续三十六小时未合眼，独自在几个布满呕吐物和排泄物的病房里来回奔波。",
        "options": [
            {
                "text": "坐在走廊地上，戴上口罩仅处理最紧急的喂药需求",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 20, "msg": "你通过降低服务质量保留了体力。夜班结束，你领取了常规的加班费。"},
                    {"give_wound": "w_eq_compassion_fatigue", "energy": 0, "hunger": 0, "money": -15, "msg": "忽视排泄物加剧了病房的恶劣环境。长期的压抑让你陷入了深层的情感麻木，并被扣除了薪水。"}
                ]
            },
            {
                "text": "机械地清理所有病床，封闭自己的感官认知",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 40, "msg": "物理清理任务按时完成。你以极高的工作强度换取了额外的全勤奖金。"},
                    {"give_wound": "w_eq_compassion_fatigue", "energy": 0, "hunger": 0, "money": 0, "msg": "封闭感官引发了心理防御机制的反噬。你失去了对外界的正常反馈，在麻木中完成了工作。"}
                ]
            },
            {
                "text": "强打精神，挨个高强度安抚每一名哭闹的儿童直到天亮",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 70, "msg": "高强度的安抚稳定了病房的情绪。你耗尽了心血，获取了社会捐赠资金中的专项护理奖金。"},
                    {"give_wound": "w_eq_compassion_fatigue", "energy": 0, "hunger": 0, "money": -20, "msg": "超负荷的共情彻底击穿了你的心理防线。你在天亮时失去了对周围刺激的反应，并承担了点滴错漏的罚款。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "发现院长办公室囤积着捐赠的特效退烧药，砸开门锁直接分配给儿童",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 50, "msg": "药物迅速压制了高烧。你截留了部分药物用于变现，平息了病房的混乱。"},
                {"give_wound": "w_eq_compassion_fatigue", "energy": 0, "hunger": 0, "money": -15, "msg": "破坏门锁的行为被监控拍下。你被强制要求赔偿高昂的修理费，深层的道德冲突导致了严重的情感耗竭。"}
            ]
        }
    },
    {
        "id": "ev_char1_i1",
        "title": "铁栏外的等候",
        "desc": "每天下午，都有一个穿着破旧校服的男孩隔着铁栏杆，呆呆地望着院内一名患有先天疾病的小女孩。今天男孩没有出现，但在铁栏下方的泥土里，半埋着一张被撕去一半的蜡笔画。",
        "options": [
            {
                "text": "跪在泥地中，使用树枝小心翼翼地将其完整挖出",
                "outcomes": [
                    {"give_item": "item_half_crayon_drawing", "energy": -2, "hunger": 0, "money": -10, "msg": "物理挖掘保全了画纸的结构。你消耗了休息时间，被扣除了少许离岗费，但获得了这半张画纸。"},
                    {"give_item": "item_half_crayon_drawing", "energy": -4, "hunger": 0, "money": -30, "msg": "挖掘过程中弄脏了院方统一定制的制服。你缴纳了清洗罚款并消耗了体力，最终将画纸收进口袋。"}
                ]
            },
            {
                "text": "使用扫帚，隔着铁栏杆将其强行勾进院内",
                "outcomes": [
                    {"give_item": "item_half_crayon_drawing", "energy": 0, "hunger": 0, "money": 0, "msg": "操作迅速且未引起注意。你平稳地获取了画纸，未产生任何资源损耗。"},
                    {"give_item": None, "energy": -2, "hunger": 0, "money": -15, "msg": "扫帚划破了画纸的边缘。你未能获取物品，并因破坏环境卫生被罚款。"}
                ]
            },
            {
                "text": "将其视作垃圾直接扫入簸箕，并把旁边的几个空饮料瓶拿去废品站",
                "outcomes": [
                    {"give_item": None, "energy": 0, "hunger": 0, "money": 35, "msg": "你摒弃了不必要的干预。废品变现为你带来了实打实的现金收益。"},
                    {"give_item": None, "energy": 0, "hunger": 0, "money": -15, "msg": "废品站拒收了这些破损的瓶子。你消耗了搬运的时间，一无所获。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读出画纸上留下的暗号，在不远处的砖缝里找到了男孩留给妹妹的生活费",
            "outcomes": [
                {"give_item": "item_half_crayon_drawing", "energy": 0, "hunger": 0, "money": 40, "msg": "隐秘的信息传递得以完成。你获取了这半张画纸，并抽取了砖缝里的部分现金作为跑腿费。"},
                {"give_item": "item_half_crayon_drawing", "energy": -2, "hunger": 0, "money": -10, "msg": "砖缝里藏有防盗的图钉。你在伸手时被刺伤，支付了创可贴的费用，最终拿到了画纸。"}
            ]
        }
    }
],

"charity_3": [
    {
        "id": "ev_char3_k1",
        "title": "被拆散的兄妹",
        "desc": "在审核一份跨国领养档案时，你发现这对相依为命的兄妹将被分配给两个不同国家的家庭。哥哥死死抓着妹妹的手，在评估室里拒绝分开。中介催促你尽快在‘同意分离’的评估单上签字。",
        "options": [
            {
                "text": "拒绝签字，并用自己的工资给他们办理暂缓领养的手续",
                "outcomes": [
                    {"give_wound": None, "karma": 15, "energy": -10, "hunger": 0, "money": -30, "msg": "你提交了暂缓申请。繁琐的手续费让你承担了经济损失，但兄妹得以暂时留在同一家福利机构。"},
                    {"give_wound": None, "karma": 15, "energy": -20, "hunger": -10, "money": -80, "msg": "中介向主管投诉了你的阻挠。你承担了高昂的违约金并遭到了严厉警告，兄妹暂时避免了分离。"}
                ]
            },
            {
                "text": "在表格里记录兄妹有严重的分离焦虑障碍，建议联合领养",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "客观的医学评估让接收方产生了犹豫。中介被迫寻找可以联合领养的家庭，你尽到了文书职责。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 35, "msg": "中介直接撕毁了你写的报告并重新打印了一份空白表格。你收取了重新填表的跑腿费，配合完成了盖章。"}
                ]
            },
            {
                "text": "无视哭喊，迅速盖章完成评估，换取中介的快速通道费",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 180, "msg": "冰冷的印章切断了他们的物理联系。你高效率地完成了审批，中介将大笔现金转入了你的账户。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 50, "msg": "女孩在绝望中咬伤了中介。你因为未能有效控制评估现场的秩序，仅拿到了最低额度的手续费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "洞察到中介因护照即将过期而急于脱手，要挟其必须修改为联合领养",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 90, "msg": "精准的施压迫使中介妥协。对方不仅办理了联合手续，还支付了封口费以掩盖签证瑕疵。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 150, "msg": "中介宁愿塞给你一笔巨款也要强行推进流程。你收下了现金，看着这对兄妹被分别送上不同的转运车。"}
            ]
        }
    },
    {
        "id": "ev_char3_k2",
        "title": "蹊跷的体检单",
        "desc": "在回访一个已经被外籍家庭领养的儿童时，你发现孩子被频繁安排进行抽血和骨髓配型等超常规体检。领养家庭的私人医生试图用一笔现金让你在回访报告上写下‘一切正常’。",
        "options": [
            {
                "text": "强行带走孩子，并自费送往公立医院做深度伤情鉴定",
                "outcomes": [
                    {"give_wound": None, "karma": 15, "energy": -10, "hunger": 0, "money": -35, "msg": "公立医院的报告证实了违规行为。你垫付了鉴定费并介入了繁杂的报警流程，孩子脱离了该家庭。"},
                    {"give_wound": None, "karma": 15, "energy": -25, "hunger": 0, "money": -90, "msg": "私人医生的保镖拦住了你。你在冲突中缴纳了私闯民宅的罚款，但警方由于动静过大介入了调查。"}
                ]
            },
            {
                "text": "拒绝收钱，在报告里隐晦地记录下体检过于频繁的疑点",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "隐晦的记录引起了上级复核员的系统预警。你没有直接激怒私人医生，完成了初步的合规上报。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 30, "msg": "私人医生直接动用人脉从系统中删除了你的报告。你只得到了他出于嘲讽丢在桌上的几张钞票。"}
                ]
            },
            {
                "text": "收下现金，在回访报告上勾选‘家庭环境优越，儿童健康快乐’",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 190, "msg": "虚假的文字掩盖了潜在的罪恶。私人医生对你的配合十分满意，直接结清了极高的封口费。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 45, "msg": "你在做假账时填错了核心日期。对方极不耐烦地扣除了大部分贿赂，你仅拿到一点微薄的油水。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "看穿私人医生害怕非法行医执照被吊销的恐惧，反向恐吓其停止体检",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 110, "msg": "抓准其软肋使其被迫停止了对孩子的医疗伤害。你顺手截留了桌上原本用于贿赂的资金。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 160, "msg": "医生决定销毁证据并连夜转移孩子。你拿到了他为了拖延时间支付的巨款，但失去了该儿童的追踪线索。"}
            ]
        }
    },
    {
        "id": "ev_char3_k3",
        "title": "退回的残次品",
        "desc": "一名被领养后又被退回的女孩坐在福利院门口。领养家庭以她‘智力发育迟缓’为由拒绝支付违约金。按照规定，一旦你在表格上打上‘残次’标签，她将永远失去再次被领养的资格。",
        "options": [
            {
                "text": "陪着她一整夜，耐心教她做基础的智力测试题以证明其健康",
                "outcomes": [
                    {"give_wound": None, "karma": 15, "energy": -15, "hunger": -10, "money": -20, "msg": "一整夜的测试证明了她只是处于应激状态。你耗费了大量精力并自费购买了教具，保住了她的正常评级。"},
                    {"give_wound": None, "karma": 15, "energy": -25, "hunger": -15, "money": -50, "msg": "女孩因为过度惊吓始终无法开口。你不仅白熬了一夜，还被主管扣除了逾期未定级的行政罚款。"}
                ]
            },
            {
                "text": "利用权限偷偷修改退回原因，将其伪造为‘领养家庭经济破产’",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "文书系统的漏洞掩盖了不利标签。女孩重新进入了正常的匹配队列，未留下人工干预的痕迹。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 35, "msg": "修改记录被系统稽查发现。你被迫缴纳了操作失误的罚金，退回原因依然被标记为智力缺陷。"}
                ]
            },
            {
                "text": "顺着领养家庭的话术，快速给她打上残次标签并收取重新匹配的手续费",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 170, "msg": "你高效地处理了这桩退单。领养家庭顺利脱身，你获取了丰厚的违规撤档手续分成。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 40, "msg": "领养家庭在交完最低手续费后立刻驾车离开。你承担了文书录入的繁杂工作，收益极低。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "洞悉领养家庭试图掩盖躯体虐待痕迹的真相，用验伤报告勒索巨款",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 130, "msg": "恐惧使对方交出了巨额赔偿。你用这笔钱在海外为女孩设立了匿名信托，并保留了一部分作为操作佣金。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 150, "msg": "对方的律师团队迅速介入。你收下了他们私下给出的庭外和解费停止了调查，女孩依然背负了残次标签。"}
            ]
        }
    },
    {
        "id": "ev_char3_k4",
        "title": "幽灵航班",
        "desc": "你查到一架即将起飞的国际航班上，有十几名未经过你最后签字审批的孤儿。机构主管要求你在后补名单上立刻签字，声称这是为了赶签证有效期的‘特殊情况’。",
        "options": [
            {
                "text": "立刻驱车赶往机场，试图在安检口拦截这批手续不全的儿童",
                "outcomes": [
                    {"give_wound": None, "karma": 15, "energy": -12, "hunger": 0, "money": -40, "msg": "你在登机口拦下了他们。高昂的交通费和违章罚单让你损失惨重，但保住了这批孤儿的去向安全。"},
                    {"give_wound": None, "karma": 15, "energy": -25, "hunger": 0, "money": -85, "msg": "航班已经起飞。你在高速上疲于奔命并违章多次，背负了账单，却只能看着飞机升入云端。"}
                ]
            },
            {
                "text": "故意在审批系统里连续输入错误的密码，强行锁定档案以拖延时间",
                "outcomes": [
                    {"give_wound": None, "karma": 8, "energy": 0, "hunger": 0, "money": 0, "msg": "系统锁死触发了总部的安全核查。航班被迫延误，你没有留下直接抗命的证据。"},
                    {"give_wound": None, "karma": -4, "energy": 0, "hunger": 0, "money": 25, "msg": "主管强行使用物理备用秘钥通过了审批。你被当成了系统故障的替罪羊，收到了一笔微薄的遣散费。"}
                ]
            },
            {
                "text": "快速签下所有的名字，领取主管提前准备好的特殊加班费",
                "outcomes": [
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 200, "msg": "你补齐了罪恶链条上的最后一环。孩子们被送往未知的海外机构，你获取了极高的签字提成。"},
                    {"give_wound": None, "karma": -6, "energy": 0, "hunger": 0, "money": 50, "msg": "签名时因为纸张破损导致文件需要重打。主管怒骂着扣除了你大部分奖金，你只拿到了底薪。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读取主管电脑里与人口贩卖组织的邮件记录，将数据打包发给国际刑警",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 100, "msg": "铁证如山，航班在降落前被警方控制。你通过匿名渠道获得了官方下发的跨国案件线索奖励。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 160, "msg": "主管发现了你的窃取行为。他用一笔巨款强行买断了你的数据载体，航班按计划飞向了目的地。"}
            ]
        }
    },
    {
        "id": "ev_char3_w1",
        "title": "夜访贫民窟",
        "desc": "为了追查一个失去联系的领养家庭，你深夜孤身深入城中村的贫民窟。你在一个上锁的地窖里听到了微弱的孩童哭声，但周围的几名地痞正冷冷地注视着你。",
        "options": [
            {
                "text": "缓慢退回主干道，呼叫警方并提供模糊的卫星定位",
                "outcomes": [
                    {"give_wound": None, "energy": -5, "hunger": 0, "money": 40, "msg": "警方接管了现场勘查。你保全了自身安全，拿到了机构下发的基础夜勤出车费。"},
                    {"give_wound": "w_health_blunt_trauma", "energy": -5, "hunger": 0, "money": 10, "msg": "地痞发现了你的窥探并投掷石块。你被砸中背部，带着皮下血肿和微薄的出车费逃离了现场。"}
                ]
            },
            {
                "text": "举起防身喷雾，试图强行利用钝器砸开地窖的挂锁",
                "outcomes": [
                    {"give_wound": None, "energy": -10, "hunger": 0, "money": 90, "msg": "你的强硬姿态吓退了部分人员。你成功砸开锁提取了孩子，家属后续支付了高昂的感谢金。"},
                    {"give_wound": "w_health_blunt_trauma", "energy": -15, "hunger": 0, "money": 0, "msg": "地痞一拥而上对你进行了殴打。你遭受了严重的钝器创伤，锁未能砸开，在昏迷边缘勉强逃脱。"}
                ]
            },
            {
                "text": "拿出全部现金贿赂地痞，换取直接进入地窖带走孩子的机会",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 180, "msg": "金钱交易在黑市极为有效。你用现金换回了目标，雇主事后补偿了你极高额的赏金。"},
                    {"give_wound": "w_health_blunt_trauma", "energy": 0, "hunger": 0, "money": -30, "msg": "地痞收了钱依然对你拳打脚踢。你在殴打中受了重伤，不仅损失了本金，还被扔出了深巷。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "看出地痞只是拿钱办事的临时工，用更为凶狠的黑道切口将其吓退",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 140, "msg": "心理战术彻底压制了对方。你兵不血刃地带走了孩子，并顺手截获了地痞丢弃在桌上的赌资。"},
                {"give_wound": "w_health_blunt_trauma", "energy": 0, "hunger": 0, "money": 20, "msg": "地痞头目识破了你的伪装，用钢管击中了你的肩膀。你带着深度挫伤逃脱，仅获取了少量封口费。"}
            ]
        }
    },
    {
        "id": "ev_char3_w2",
        "title": "冰冷的数据海",
        "desc": "由于近期儿童失踪案频发，你需要连续四十八小时在高对比度的屏幕前，交叉比对上万份真假参半的领养资金流水账单。每一行错漏的数据背后都可能是一个陷入深渊的孩子。",
        "options": [
            {
                "text": "设定严格的定时休息，仅完成最基础的账目异常核对",
                "outcomes": [
                    {"give_wound": None, "energy": -5, "hunger": 0, "money": 45, "msg": "你维持了神经中枢的稳定。虽然查出的线索比例不高，但获取了基础的数据处理津贴。"},
                    {"give_wound": "w_intuition_cognitive_dissociation", "energy": -5, "hunger": 0, "money": 15, "msg": "零碎的数据依然导致你被频繁召回重做。高压复核诱发了短暂的认知解离，你勉强拿到了补偿金。"}
                ]
            },
            {
                "text": "喝下大量的浓缩咖啡，强迫自己筛查出所有可疑的资金流向",
                "outcomes": [
                    {"give_wound": None, "energy": -10, "hunger": 0, "money": 100, "msg": "你以极高的准确率找出了黑产网络。警方根据线索采取行动，你获取了丰厚的信息分析提成。"},
                    {"give_wound": "w_intuition_cognitive_dissociation", "energy": -15, "hunger": 0, "money": 0, "msg": "海量的负面数据冲击导致了大脑皮层过载。你陷入了严重的现实抽离感，分析工作被迫中断。"}
                ]
            },
            {
                "text": "注射非处方精神兴奋剂，在极端的亢奋中试图将整个网络连根拔起",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 210, "msg": "化学物质让你化身为无情的检索机器，揪出了所有的隐藏账目。机构下发了顶格的数据攻坚奖金。"},
                    {"give_wound": "w_intuition_cognitive_dissociation", "energy": 0, "hunger": 0, "money": -40, "msg": "药效反噬与海量数据同时摧毁了你的认知机制。你在深度的解离状态中丧失了行动力，并支付了急救费用。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "识别出数据库后门的自动刷新规律，编写自动化比对脚本代替人工筛查",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 160, "msg": "技术手段完美替代了肉体消耗。脚本高效完成了比对，你以零健康损耗获取了巨额奖金。"},
                {"give_wound": "w_intuition_cognitive_dissociation", "energy": 0, "hunger": 0, "money": 20, "msg": "脚本触发了黑客的反制程序，屏幕疯狂闪烁高频乱码。突如其来的视觉污染诱发了你的认知断层。"}
            ]
        }
    },
    {
        "id": "ev_char3_i1",
        "title": "跌落的同心结",
        "desc": "一辆涉外领养机构的中巴车停在福利院门外。健康的妹妹被强行抱上车，而被判定为‘残次’的哥哥被保安锁在铁门内。绝望中，哥哥将一枚贴身的纯银同心结抛向车窗，却重重砸在铁栅栏上。银丝断裂，半个同心结掉落在你脚边布满油污的排水沟里，中巴车在妹妹的哭喊声中绝尘而去。",
        "options": [
            {
                "text": "跪在油污中，伸手探入散发着恶臭的排水沟将其捞出",
                "outcomes": [
                    {"give_item": "item_severed_silver_knot", "energy": -5, "hunger": 0, "money": -15, "msg": "污水的腐蚀性导致表皮刺痛。你因制服大面积污损被扣除了仪表维护费，但将这半截纯银信物攥在了手里。"},
                    {"give_item": "item_severed_silver_knot", "energy": -15, "hunger": 0, "money": -40, "msg": "下水道边缘生锈的铁丝划破了你的手腕。你不得不支付破伤风疫苗的费用，在生理疼痛中捞出了这件物品。"}
                ]
            },
            {
                "text": "站在一旁，用记录板的边缘尝试将下水道里的银结挑上来",
                "outcomes": [
                    {"give_item": "item_severed_silver_knot", "energy": 0, "hunger": 0, "money": 0, "msg": "物理杠杆发挥了作用。你避开了污水的直接接触，平稳地获取了这枚断裂的物品。"},
                    {"give_item": None, "energy": -10, "hunger": 0, "money": -25, "msg": "记录板滑脱，导致银结掉入了更深的地下管网。你一无所获，并因为拖延了外勤时间被处以罚款。"}
                ]
            },
            {
                "text": "无视地上的落物，快步走向中介车辆索要本次现场评估的出车费",
                "outcomes": [
                    {"give_item": None, "energy": 0, "hunger": 0, "money": 150, "msg": "你维持了绝对的职业冷漠。中介对你的高效配合表示满意，当场结清了高额的评估费。"},
                    {"give_item": None, "energy": 0, "hunger": 0, "money": -20, "msg": "中巴车为了赶航班加速驶离，险些将你撞倒。你不仅未能拿到出车费，还在躲避时丢失了随身的零钱。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "拾起银结，走到铁门前将中巴车的车牌号写在手心展示给哥哥看",
            "outcomes": [
                {"give_item": "item_severed_silver_knot", "energy": 0, "hunger": 0, "money": 80, "msg": "你为门内的人提供了一丝追踪的物理线索。哥哥隔着铁门向你跪下，将一卷零碎现金塞出栏杆作为报酬，你带走了银结。"},
                {"give_item": "item_severed_silver_knot", "energy": -10, "hunger": 0, "money": -35, "msg": "保安察觉了你向门内传递信息的动作。你被迫支付了封口费才免于被系统上报，在体力消耗中拿走了这枚物品。"}
            ]
        }
    }
],
"corporate_3": [
    {
        "id": "ev_corp3_k1",
        "title": "最后的宽限",
        "desc": "你面对的是一家生产残疾人辅具的小型工厂创始人。他跪在地板上，请求你将强制清算程序延后三天，以等待一笔能保住所有残疾工人岗位的政府过桥资金。按规章，你的部门今天必须贴上封条。",
        "options": [
            {
                "text": "利用部门主管的自由裁量权，在系统中将清算日期强行向后拖延",
                "outcomes": [
                    {"give_wound": None, "karma": 6, "energy": -10, "hunger": 0, "money": -30, "msg": "你通过权限变更争取了时间。工厂获得了过桥资金，但你因为违规操作被扣除了部分项目绩效。"},
                    {"give_wound": None, "karma": 6, "energy": -20, "hunger": 0, "money": -80, "msg": "拖延行为触发了风控系统的警报。你被内部审计约谈，不仅缴纳了罚款，还在高压盘问中耗尽了精力。"}
                ]
            },
            {
                "text": "将其档案暂时归入数据异常池，使其在批处理脚本中被跳过",
                "outcomes": [
                    {"give_wound": None, "karma": 6, "energy": 0, "hunger": 0, "money": 0, "msg": "系统漏洞提供了短暂的庇护。工厂得到了喘息的机会，你未在操作日志中留下直接证据。"},
                    {"give_wound": None, "karma": -8, "energy": 0, "hunger": 0, "money": 35, "msg": "数据池在当晚被全面清理。封条被强制贴上，你因未能及时处置收取了极低的跑腿补偿。"}
                ]
            },
            {
                "text": "拒绝任何情感绑架，当场指挥法务人员查封所有的核心生产线",
                "outcomes": [
                    {"give_wound": None, "karma": -15, "energy": 0, "hunger": 0, "money": 210, "msg": "冰冷的程序碾碎了希望。资产被迅速剥离出售，你获得了极高的处置效率奖金。"},
                    {"give_wound": None, "karma": -15, "energy": 0, "hunger": 0, "money": 50, "msg": "工人的激烈抗拒导致部分机器受损。资产折价拍卖，你的提成收益被大幅削减。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "查阅该企业的专利池，通过私人渠道联系收购方以保全其实体运作",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 130, "msg": "资本运作完成了曲线救国。收购方接盘了债务与工厂，你收取了一笔居间服务费。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 160, "msg": "收购方仅买走了专利并解散了工厂。你得到了更高额的线索费，未能改变底层的命运。"}
            ]
        }
    },
    {
        "id": "ev_corp3_k2",
        "title": "隐匿的抚恤金",
        "desc": "在清算一家涉嫌非法集资的皮包公司时，你发现其对公账户中有一笔被刻意隐藏的资金。这笔钱原本是用于赔偿几名在建材事故中丧生的农民工家属的抚恤金，资方要求将其全部划入不良资产回收池。",
        "options": [
            {
                "text": "编写一段反向溯源脚本，将该笔资金强行原路退回至家属的信托账户",
                "outcomes": [
                    {"give_wound": None, "karma": 6, "energy": -12, "hunger": 0, "money": -40, "msg": "你完成了底层资金的转移。这笔钱交到了家属手中，但你在平账时消耗了大量精力，并被扣除了奖金。"},
                    {"give_wound": None, "karma": 6, "energy": -25, "hunger": 0, "money": -90, "msg": "资金拦截引发了资方审计。你被迫承认操作失误，缴纳了高额罚金，在极度的疲倦中保住了这笔赔偿。"}
                ]
            },
            {
                "text": "将该笔资金挂入长期的司法争议代码下，使其无法被任何一方提取",
                "outcomes": [
                    {"give_wound": None, "karma": 6, "energy": 0, "hunger": 0, "money": 0, "msg": "资金被锁死在中间状态。你阻断了资方的贪婪，也没有因此承担直接的财务损失。"},
                    {"give_wound": None, "karma": -8, "energy": 0, "hunger": 0, "money": 45, "msg": "资方的法务团队在次日解除了代码锁定。资金被成功回收，你得到了一点协助处置费。"}
                ]
            },
            {
                "text": "严格执行接收程序，将抚恤金一分不差地转入公司的利润报表",
                "outcomes": [
                    {"give_wound": None, "karma": -15, "energy": 0, "hunger": 0, "money": 220, "msg": "资本的胃口得到了满足。这笔沾满血泪的钱被合法洗白，你获得了顶格的绩效分红。"},
                    {"give_wound": None, "karma": -15, "energy": 0, "hunger": 0, "money": 60, "msg": "家属在公司楼下引发了小规模抗议。公关费用的支出导致你的奖金池被部分克扣。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "利用监管机构的反洗钱条款，匿名冻结资方的接收通道以逼迫其放款",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 110, "msg": "监管的介入迫使资方低头。抚恤金被合规下发，你截取了资方为了解冻账户提供的加急费。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 170, "msg": "资方动用高层关系压下了监管调查。你利用信息差向资方索取了内部排雷奖金，资金最终被吞没。"}
            ]
        }
    },
    {
        "id": "ev_corp3_p1",
        "title": "离岸的幽灵账目",
        "desc": "在处置一家大型破产电商的资产时，系统发现了其隐藏在开曼群岛的复杂离岸信托网络。这些被加密的幽灵账目构成了极其庞大的资金池，破解它需要极高的专业知识与精力。",
        "options": [
            {
                "text": "搭建分布式的多维数据模型，对离岸账户的资金流转节点进行逐一击破",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -15, "hunger": 0, "money": -30, "msg": "你通过庞大的算力与脑力解开了加密网络。资产被成功锁定，你的金融穿透技术大幅提升。"},
                    {"give_wound": None, "prof": 20, "energy": -30, "hunger": 0, "money": -70, "msg": "模型在运算中途遭遇逻辑死锁。你自费购买了外部数据接口才完成任务，精力几近枯竭。"}
                ]
            },
            {
                "text": "套用常规的反避税算法进行模糊比对，尝试抓取表层资金",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "基础算法捕获了部分外围资金。你熟悉了跨境资产处置的基本流程。"},
                    {"give_wound": None, "prof": -10, "energy": 15, "hunger": 0, "money": 0, "msg": "反避税算法触发了对方的警报并被踢出系统。你在等待网络重置的过程中获得了休息。"}
                ]
            },
            {
                "text": "放弃对离岸资金的追索，直接将国内实体以底价打包抛售给指定机构",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 190, "msg": "你用最快的速度完成了资产剥离。指定的接盘方私下向你转入了一笔高昂的居间费用。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 40, "msg": "抛售价格过低引起了债权人委员会的质疑。你的佣金被冻结，仅收到基础的处理费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "追踪其加密货币钱包的哈希签名，绕过信托法直接接管底层数字资产",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 140, "msg": "降维打击摧毁了对方的资金壁垒。大笔数字资产被强制转移，你获得了公司下发的技术突破奖。"},
                {"give_wound": None, "prof": 0, "energy": -25, "hunger": 0, "money": 50, "msg": "哈希签名的破解引发了网络防御反击。你在高压抗衡中保住了部分设备，仅获取了少量补助。"}
            ]
        }
    },
    {
        "id": "ev_corp3_p2",
        "title": "恶意做空的漏洞",
        "desc": "你负责处置的一家科技企业实际上遭遇了恶意的做空袭击。做空机构的合同中存在一个极为隐蔽的法律漏洞，如果能够找出并启动反向诉讼，能将该企业的估值拉回正常水平。",
        "options": [
            {
                "text": "通宵翻阅浩如烟海的并购法案与历史判例，寻找推翻合同的底层逻辑",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -12, "hunger": 0, "money": -20, "msg": "你找出了致命的法律瑕疵。企业免于被贱卖，你对商业并购法则的理解达到了新的高度。"},
                    {"give_wound": None, "prof": 20, "energy": -35, "hunger": 0, "money": -60, "msg": "复杂的条款导致了分析偏差。你被迫重新聘请外部律师进行修正，承担了高额咨询费与精力损耗。"}
                ]
            },
            {
                "text": "使用常规的格式合同审查工具，进行基础的合规性检验",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "工具未能发现深层漏洞。你按照标准流程完成了处置，提升了常规操作的熟练度。"},
                    {"give_wound": None, "prof": -10, "energy": 0, "hunger": -15, "money": 0, "msg": "审查工具发生崩溃。你不得不手工重新核对基础数据，消耗了进食的时间。"}
                ]
            },
            {
                "text": "无视做空事实，直接与做空机构达成私下协议，快速推进低价清算",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 200, "msg": "你成为了做空者的帮凶。企业被彻底拆解，你获取了对方承诺的巨额暗箱提成。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 45, "msg": "私下协议的细节被泄露。你的操作权限受到限制，仅拿到了保底的清算工资。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "洞悉做空机构背后的空壳资本结构，反向发送恶意收购要约进行威慑",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 150, "msg": "精准的威慑迫使做空方撤回了合同。企业估值恢复，你展示了极强的金融操盘能力并获重赏。"},
                {"give_wound": None, "prof": 0, "energy": -25, "hunger": 0, "money": 30, "msg": "对方的反扑导致你的工作终端被锁定。你在高压中强行解除了锁定，未能完成威慑。"}
            ]
        }
    },
    {
        "id": "ev_corp3_w1",
        "title": "困兽的焦土",
        "desc": "在强制接收一处破产厂房时，绝望的厂长将自己反锁在储有大量工业溶剂的库房内，一手举着打火机，一手拿着股权转让书，嘶吼着要将所有资产付之一炬。",
        "options": [
            {
                "text": "立即后退撤出危险区域，呼叫消防并任由其点燃库房边缘",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 40, "msg": "消防扑灭了火势。资产受损导致估值下降，你获取了基础的风险处置费。"},
                    {"give_wound": "w_intuition_anxiety", "energy": 0, "hunger": 0, "money": 15, "msg": "厂长的绝望嘶吼与火光对你的神经造成了冲击。在事后你产生了强烈的焦虑感，领取了极少的补贴。"}
                ]
            },
            {
                "text": "站在门外，运用极具压迫性的法律话术对其进行冷酷的心理施压",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 120, "msg": "高压话术摧毁了他的心理防线。厂长崩溃投降，资产完好无损，你获得了高额的谈判奖金。"},
                    {"give_wound": "w_intuition_anxiety", "energy": 0, "hunger": 0, "money": 0, "msg": "施压过程中对方疯狂的自残行为超出了你的预判。中枢神经的极度紧绷诱发了广泛性焦虑。"}
                ]
            },
            {
                "text": "趁其不备砸破通风窗，在引燃瞬间跃入库房进行物理夺夺",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 240, "msg": "极端的暴力突入控制了局面。你将资产的损失降到了最低，公司高层下发了顶格的风险排除奖励。"},
                    {"give_wound": "w_intuition_anxiety", "energy": 0, "hunger": 0, "money": -40, "msg": "溶剂的挥发气体与近距离的生死博弈破坏了你的神经递质。你患上了严重的偏执性焦虑，并承担了制服损毁费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "闻出所谓的高危溶剂其实是掺水的劣质清洁剂，推开门从容地点燃一根烟",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 170, "msg": "绝对的理智碾压了闹剧。你用气场震慑了对方，顺利完成资产交接并拿走全额奖金。"},
                {"give_wound": "w_intuition_anxiety", "energy": 0, "hunger": 0, "money": 20, "msg": "虽然识破了溶剂，但厂长绝望下掏出了利器。你在躲闪中神经高度应激，带着轻度焦虑拿到了少许补偿。"}
            ]
        }
    },
    {
        "id": "ev_corp3_w2",
        "title": "机房的毒气",
        "desc": "一家被并购的数据中心为了防止核心资产被你接管，恶意触发了机房的海龙气体灭火系统。致命的惰性气体正在迅速排空室内的氧气，而你必须在三十秒内拔出主服务器的物理硬盘。",
        "options": [
            {
                "text": "停止进入，等待气体排放完毕后回收残存的外围数据",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 50, "msg": "你规避了窒息风险。虽然核心数据被物理破坏，但外围数据的回收为你带来了基础报酬。"},
                    {"give_wound": "w_iq_cerebral_vasospasm", "energy": 0, "hunger": 0, "money": 10, "msg": "泄露的微量气体依然刺激了你的呼吸道。脑部出现了轻微缺氧性痉挛，收益寥寥。"}
                ]
            },
            {
                "text": "深吸一口气冲入机房，强行解锁机柜提取主硬盘",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 130, "msg": "屏息行动确保了核心资产的保全。你带着硬盘冲出机房，获取了极高的抢险提成。"},
                    {"give_wound": "w_iq_cerebral_vasospasm", "energy": 0, "hunger": 0, "money": 0, "msg": "高浓度的惰性气体导致脑血管发生剧烈收缩。你在剧烈的偏头痛中跌跌撞撞地退了出来。"}
                ]
            },
            {
                "text": "无视气体浓度，在机房内部终端上直接敲击覆写命令以篡改数据归属",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 250, "msg": "在缺氧边缘完成的底层篡改。你将整座数据中心的价值翻倍，获得了难以置信的超额奖金。"},
                    {"give_wound": "w_iq_cerebral_vasospasm", "energy": 0, "hunger": 0, "money": -50, "msg": "严重的缺氧导致中枢神经系统短暂受损。覆写失败，你支付了急救吸氧费用，头痛欲裂。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "入侵大楼的新风系统控制端，反向开启强排风在十秒内抽空毒气",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 190, "msg": "技术干预从根本上解除了物理威胁。你安全地回收了所有硬盘，并得到了总部的技术嘉奖。"},
                {"give_wound": "w_iq_cerebral_vasospasm", "energy": 0, "hunger": 0, "money": 25, "msg": "新风系统启动引发了气压剧变。你的颅内压受到压迫导致脑血管痉挛，仅获取了少量补助。"}
            ]
        }
    },
    {
        "id": "ev_corp3_i1",
        "title": "地下暗格的祭坛",
        "desc": "在查封一家表面上因资金链断裂而破产的古董贸易公司时，你在其地下金库的最深处发现了一个未在登记册上的暗格。里面没有金条，只有一座令人极度不安的无面者雕像，以及一枚散发着冰冷气息的暗金色几何残片。破产的老板在卷宗里疯癫地写着‘天空是一个盖子’。",
        "options": [
            {
                "text": "将暗格里的物品标记为毫无价值的废弃陈设，悄悄将那枚残片装进大衣内侧",
                "outcomes": [
                    {"give_item": "item_dark_gold_fragment", "energy": -15, "hunger": 0, "money": -20, "msg": "强行带走这件物品让你感到一阵难以名状的心悸。你在虚弱中扣除了部分工时费，但获取了这枚残片。"},
                    {"give_item": "item_dark_gold_fragment", "energy": -30, "hunger": 0, "money": -60, "msg": "暗格触发了某种尖锐的次声波防盗警报。你缴纳了违规操作罚金并在剧烈的头痛中逃离，但残片已在你的口袋里。"}
                ]
            },
            {
                "text": "装作不经意地将其踢入自己放在桌下的公文包中，继续盘点外围账目",
                "outcomes": [
                    {"give_item": "item_dark_gold_fragment", "energy": 0, "hunger": 0, "money": 0, "msg": "隐蔽的动作没有引起任何物理波澜。你平稳地获取了这件散发着诡异气息的物品。"},
                    {"give_item": None, "energy": -15, "hunger": 0, "money": -30, "msg": "公文包的锁扣莫名其妙地弹开了。物品滑落进更深的夹层缝隙，你未能获取，并在烦躁中损失了精力。"}
                ]
            },
            {
                "text": "无视这种神神叨叨的布置，直接将雕像底座的镀金层暴力剥离用以变现",
                "outcomes": [
                    {"give_item": None, "energy": 0, "hunger": 0, "money": 180, "msg": "你粉碎了神秘主义的伪装，将其转化为纯粹的黄金价值。一大笔现金汇入了你的账户。"},
                    {"give_item": None, "energy": 0, "hunger": 0, "money": -20, "msg": "剥离过程中镀金层发生碎裂划伤了你的手。你放弃了提炼，并支付了破伤风的处理费用。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "阅读卷宗上的疯癫文字，找到了解开祭坛磁场锁定的逆向序列，将残片安全取下",
            "outcomes": [
                {"give_item": "item_dark_gold_fragment", "energy": 0, "hunger": 0, "money": 120, "msg": "你通过解析疯狂的逻辑解除了物理限制。不仅拿到了残片，还顺带变卖了保险箱里的隐藏现钞。"},
                {"give_item": "item_dark_gold_fragment", "energy": -10, "hunger": 0, "money": -40, "msg": "逆向序列导致室内的照明设备全部爆裂。你在黑暗中摸索出残片，支付了设备损毁的赔偿金。"}
            ]
        }
    }
],
"corporate_4": [
    {
        "id": "ev_corp4_k1",
        "title": "天台的对赌",
        "desc": "目标公司的创始人站在国金中心的天台边缘，拒绝签署最后一份绝对控股的对赌协议。他一旦坠落，不仅并购流程将陷入长期的司法停滞，其名下的数千名底层员工也将失去最后的遣散保障。",
        "options": [
            {
                "text": "暂停并购程序，向法务部申请延长其债务清偿的宽限期",
                "outcomes": [
                    {"give_wound": None, "karma": 6, "energy": -15, "hunger": 0, "money": -30, "msg": "你通过权限变更争取了时间。创始人走下天台，你因违背资方指令被扣除了部分项目绩效。"},
                    {"give_wound": None, "karma": 6, "energy": -30, "hunger": 0, "money": -80, "msg": "法务部拒绝了延期并对你进行了内部审查。你不仅缴纳了违规操作罚金，还在高压盘问中耗尽了精力。"}
                ]
            },
            {
                "text": "保持安全距离，通过常规的商业谈判话术试图稳定其情绪",
                "outcomes": [
                    {"give_wound": None, "karma": 6, "energy": 0, "hunger": 0, "money": 0, "msg": "冷静的沟通延缓了极端的动作。消防人员趁机将其控制，你维持了表面的职业中立。"},
                    {"give_wound": None, "karma": -8, "energy": 0, "hunger": 0, "money": 45, "msg": "创始人看穿了资本的冷酷，直接将对赌协议撕碎洒向空中。并购陷入僵局，你收取了极低的现场处置费。"}
                ]
            },
            {
                "text": "冷漠地宣读破产清算条款，指出他的死亡只会加速资产的廉价剥离",
                "outcomes": [
                    {"give_wound": None, "karma": -15, "energy": 0, "hunger": 0, "money": 280, "msg": "极致的冷酷击溃了对方最后的心理防线。创始人瘫软在地签下了协议，你获得了顶格的并购分红。"},
                    {"give_wound": None, "karma": -15, "energy": 0, "hunger": 0, "money": 60, "msg": "过度的刺激导致创始人突发心梗昏迷。并购进程被迫延后，你仅拿到基础的差旅补助。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "感知到他真正的牵挂是重病女儿的医疗费，承诺以私人名义设立匿名信托",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 160, "msg": "精准的心理锚定化解了危机。协议顺利签署，资方支付了高额奖金，你合规地提取了部分资金用于信托注资。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 210, "msg": "资方监听了谈判并强行接管了后续流程。你获得了一笔丰厚的封口费，但匿名信托的承诺被彻底撕毁。"}
            ]
        }
    },
    {
        "id": "ev_corp4_k2",
        "title": "致命的数据盘",
        "desc": "竞争对手的高管向你递交了一份含有其公司巨额财务造假的加密数据盘，希望换取并购后的副总裁职位。这份数据一旦提交给监管层，对手公司将瞬间退市，但同时会导致数万名散户投资者倾家荡产。",
        "options": [
            {
                "text": "将数据盘物理销毁，拒绝通过引爆系统性风险来完成恶意收购",
                "outcomes": [
                    {"give_wound": None, "karma": 6, "energy": -12, "hunger": 0, "money": -40, "msg": "你销毁了数据，散户免于被立刻收割。并购难度大幅上升，你因进度缓慢被扣减了职务津贴。"},
                    {"give_wound": None, "karma": 6, "energy": -25, "hunger": 0, "money": -90, "msg": "高管发现你没有合作意图，对你进行了报复性的商业抹黑。你花费了大量精力进行公关，承受了经济损失。"}
                ]
            },
            {
                "text": "暂存数据盘，在并购谈判桌上将其作为隐藏的筹码进行隐秘威慑",
                "outcomes": [
                    {"give_wound": None, "karma": 6, "energy": 0, "hunger": 0, "money": 0, "msg": "数据盘保持了未激活状态。对手在谈判中做出了有限让步，你推进了常规的收购流程。"},
                    {"give_wound": None, "karma": -8, "energy": 0, "hunger": 0, "money": 50, "msg": "对手高层提前察觉了数据泄露，将该高管灭口并切断了关联。你手里只剩下一堆无效的乱码，收取了少许跑腿费。"}
                ]
            },
            {
                "text": "立刻向媒体与做空机构同步抛售该数据，在市场崩盘中疯狂收割",
                "outcomes": [
                    {"give_wound": None, "karma": -15, "energy": 0, "hunger": 0, "money": 290, "msg": "你亲手引爆了金融灾难。竞争对手灰飞烟灭，散户哀鸿遍野，你在做空利润的狂欢中获取了惊人的财富。"},
                    {"give_wound": None, "karma": -15, "energy": 0, "hunger": 0, "money": 70, "msg": "监管机构迅速介入锁死了交易通道。你的做空资金被部分冻结，仅获取了少量套现收益。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "利用量化交易模型，在曝光前精准向散户账户发送预警并在底层平仓",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 150, "msg": "底层代码保护了部分脆弱的资金。做空依然完成，你在挽救散户的同时截留了机构的加急处理费。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 220, "msg": "预警机制被做空机构的算法拦截。你以信息安全为由向机构索取了巨额封口费，任由散户成为了炮灰。"}
            ]
        }
    },
    {
        "id": "ev_corp4_p1",
        "title": "毒丸计划",
        "desc": "目标公司的董事会在章程中埋下了一颗极其复杂的‘毒丸计划’。一旦你强行推进敌意收购，将自动触发海量低价新股增发，大幅稀释你方的股权价值并导致并购流产。",
        "options": [
            {
                "text": "带领法务团队逐字拆解离岸法案，寻找推翻该条款的底层逻辑瑕疵",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -18, "hunger": 0, "money": -30, "msg": "你通过极致的专业推演找到了漏洞。毒丸计划被司法冻结，你对并购法理的掌控达到了新的高度。"},
                    {"give_wound": None, "prof": 20, "energy": -40, "hunger": 0, "money": -80, "msg": "繁杂的跨国法系引发了逻辑冲突。你在无尽的案卷中耗干了精力，并自费聘请了外部顾问才勉强破局。"}
                ]
            },
            {
                "text": "使用常规的格式合同审查工具，尝试向监管部门提交反垄断申诉",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "常规申诉暂时冻结了对方的增发流程。你获得了重新谈判的窗口期。"},
                    {"give_wound": None, "prof": -10, "energy": 15, "hunger": 0, "money": 0, "msg": "监管部门驳回了申诉。你在等待下一次上诉周期的空闲中恢复了部分心力。"}
                ]
            },
            {
                "text": "动用表外资金，暗中贿赂目标公司的多名独立董事以废除该计划",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 270, "msg": "资本的腐蚀性瓦解了法理防御。毒丸计划被内部投票废除，你获取了资方提供的高额暗箱操作佣金。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 50, "msg": "行贿邮件被内控系统拦截。你的收购权限被暂时降级，仅获取了最基础的职务底薪。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "识别出起草该计划的律师在条款中留下的隐秘后门，直接触发反向收购",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 180, "msg": "降维打击摧毁了对方的防御体系。毒丸计划成为了你方吞并的助力，你获得了惊人的项目提成。"},
                {"give_wound": None, "prof": 0, "energy": -30, "hunger": 0, "money": 60, "msg": "触发后门时遭遇了律师设置的二次验证陷阱。你在极限的脑力对抗中保住了项目，但收益大幅缩水。"}
            ]
        }
    },
    {
        "id": "ev_corp4_p2",
        "title": "幽灵空壳网",
        "desc": "并购目标的母公司实际上是由分布在七个避税天堂的数百个空壳公司编织的财务迷宫。必须在十二小时内穿透这层迷宫，找到其实际控制人的资金源头。",
        "options": [
            {
                "text": "部署复杂的算法模型，对所有空壳公司的资金流向进行高频交叉比对",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": -16, "hunger": 0, "money": -25, "msg": "你成功解析了错综复杂的离岸网络。资产穿透能力得到实战验证，但高强度的算力监控让你极为疲惫。"},
                    {"give_wound": None, "prof": 20, "energy": -35, "hunger": 0, "money": -70, "msg": "模型运算遭遇了对方设置的数据黑洞。你被迫手工梳理了大量账目，消耗了巨额时间和咖啡提神费。"}
                ]
            },
            {
                "text": "调取常规的商业调查数据库，进行浅层股权穿透分析",
                "outcomes": [
                    {"give_wound": None, "prof": 20, "energy": 0, "hunger": 0, "money": 0, "msg": "浅层分析锁定了几名代持人员。你稳步推进了常规的商业尽调流程。"},
                    {"give_wound": None, "prof": -10, "energy": 0, "hunger": -20, "money": 0, "msg": "常规数据库被对方提前植入了虚假信息。你被错误的数据流引导，在饥饿中浪费了大量工时。"}
                ]
            },
            {
                "text": "无视实际控制人，直接在二级市场散布目标公司财务造假的恐慌信息",
                "outcomes": [
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 260, "msg": "做空手段直接摧毁了对方的资金链。迷宫不攻自破，你从断崖式下跌的股价中狂揽收益。"},
                    {"give_wound": None, "prof": -15, "energy": 0, "hunger": 0, "money": 55, "msg": "恐慌信息被权威机构迅速辟谣。你的做空策略失败，仅拿到了一点舆论操作补偿。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "发现所有空壳公司的命名都遵循某种古老的神秘学词根，直接定位其核心财团",
            "outcomes": [
                {"give_wound": None, "prof": 25, "energy": 0, "hunger": 0, "money": 170, "msg": "你通过非商业逻辑瞬间穿透了伪装。实际控制人浮出水面，你因极高的情报效率获得了董事会的重赏。"},
                {"give_wound": None, "prof": 0, "energy": -25, "hunger": 0, "money": 40, "msg": "古老词根触发了某种未知的网络防御机制。你的设备遭到了深度破坏，耗费心力清理痕迹后仅拿到保底收入。"}
            ]
        }
    },
    {
        "id": "ev_corp4_w1",
        "title": "疯狂的破产者",
        "desc": "在查封一位突然破产的地产大鳄的顶层办公室时，你发现墙上用暗红色的颜料画满了滴血的无芒黑太阳。他突然从阴影中扑出，用碎玻璃抵住你的颈动脉，神经质地低语着‘天空是假的，我们都是磨盘下的肉’。",
        "options": [
            {
                "text": "保持绝对静止，缓慢向后退缩并触发口袋里的安保警报器",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 40, "msg": "安保人员破门而入将其制服。你规避了致命伤害，获取了公司下发的危险应对补贴。"},
                    {"give_wound": "w_intuition_paranoia", "energy": 0, "hunger": 0, "money": 20, "msg": "他绝望的低语和墙上的诡异图案在你的潜意识中扎根。你产生了严重的反应性偏执，开始怀疑周围的一切。"}
                ]
            },
            {
                "text": "运用擒拿术强行反制，试图夺下其手中的锐器以保全核心服务器",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 130, "msg": "物理对抗取得了成效。你控制了现场并保住了服务器里的加密资产，获得了高额的风险处置奖。"},
                    {"give_wound": "w_intuition_paranoia", "energy": 0, "hunger": 0, "money": 0, "msg": "碎玻璃划破了你的皮肤。更严重的是，近距离的对视让你感染了他眼底的极度疯狂，大脑边缘系统出现了应激放电。"}
                ]
            },
            {
                "text": "无视脖子上的利刃，用更凶狠的动作将其击晕，直接扫荡保险柜内的无记名债券",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 290, "msg": "极端的冷酷压制了疯狂。你将高额的不记名债券收入囊中，完成了最为丰厚的一笔资产剥离。"},
                    {"give_wound": "w_intuition_paranoia", "energy": 0, "hunger": 0, "money": -50, "msg": "疯狂的挣扎导致你的颈部被严重划伤。你在失血与极度的偏执妄想中不得不支付高昂的急救费用。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "认出他话语中关于‘伪神’的隐喻，顺着他的疯言疯语安抚其情绪",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 180, "msg": "共鸣的话语让他放下了武器并陷入了痛哭。你安全地接管了整个楼层，获取了完美的资产接收提成。"},
                {"give_wound": "w_intuition_paranoia", "energy": 0, "hunger": 0, "money": 30, "msg": "虽然安抚了对方，但深入理解这种恐怖的世界观让你的认知防线产生了裂痕。你带着深深的怀疑拿到了少部分佣金。"}
            ]
        }
    },
    {
        "id": "ev_corp4_w2",
        "title": "会议室的毒雾",
        "desc": "竞争对手在一场闭门的并购谈判中，偷偷通过中央空调释放了某种无色无味的神经干扰气体。你的视线开始模糊，对方正试图让你在神志不清的状态下签署一份放弃收购的备忘录。",
        "options": [
            {
                "text": "立刻屏住呼吸，推倒椅子冲出会议室进入通风走廊",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 50, "msg": "你迅速脱离了毒气环境。谈判被迫中止，你领取了基本的差旅补助。"},
                    {"give_wound": "w_intuition_neurotoxin", "energy": 0, "hunger": 0, "money": 15, "msg": "吸入的微量气体依然突破了血脑屏障。你出现了间歇性的偏头痛，直觉反应能力受到实质性损害。"}
                ]
            },
            {
                "text": "强忍眩晕，将备忘录塞进碎纸机后用西装捂住口鼻撤离",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 140, "msg": "物理销毁阻止了法律陷阱的生效。资方对你保护了核心利益的行为下发了高额的危机处置奖。"},
                    {"give_wound": "w_intuition_neurotoxin", "energy": 0, "hunger": 0, "money": 0, "msg": "在销毁文件时吸入了过量毒气。神经中枢出现中毒症状，你的感知能力发生了不可逆的短暂衰退。"}
                ]
            },
            {
                "text": "抡起沉重的烟灰缸砸碎全封闭的玻璃幕墙，在强风灌入中反逼对方签下收购书",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 300, "msg": "极端的暴力破局反转了局势。对方在恐慌中签下了协议，你完成了不可能的并购，获得了天文数字的分红。"},
                    {"give_wound": "w_intuition_neurotoxin", "energy": 0, "hunger": 0, "money": -40, "msg": "砸窗的过程让你长时间暴露在高浓度气体中。你不仅支付了医疗排毒费用，还因重度神经损伤被暂时停职。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "察觉到桌下隐藏的独立新风系统开关，用脚尖拨开并启动反向抽气",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 190, "msg": "环境控制权的反转让对手自食其果。你在清新的空气中看着对方瘫软，从容地完成了并购签约。"},
                {"give_wound": "w_intuition_neurotoxin", "energy": 0, "hunger": 0, "money": 25, "msg": "新风系统启动存在数秒的延迟。毒气侵蚀了你的末梢神经，你带着轻微的指尖震颤拿到了部分提成。"}
            ]
        }
    },
    {
        "id": "ev_corp4_i1",
        "title": "封存的印章",
        "desc": "在对一家涉嫌资助地下极端教派的空壳公司进行资产剥离时，你在其核心保险柜的最深处发现了一枚黑曜石印章。印章底部雕刻着一只被荆棘缝死双眼的无名神祇。接触到它的一瞬间，你脑海中闪过苍穹碎裂的幻象，以及一种极其强烈的、注定毁灭的宿命感。",
        "options": [
            {
                "text": "将其包裹在厚重的文件袋中，避开审计员的视线塞进自己的公文包",
                "outcomes": [
                    {"give_item": "item_void_obsidian_seal", "energy": -15, "hunger": 0, "money": -30, "msg": "压抑的能量场让你感到极度疲倦。你因处理缓慢被扣除了部分奖金，但成功将这枚透着诡异气息的印章带出。"},
                    {"give_item": "item_void_obsidian_seal", "energy": -30, "hunger": 0, "money": -70, "msg": "安检门发出了剧烈的电磁干扰警报。你花费了高昂的代价打点安保人员，在精神近乎崩溃的边缘保留了物品。"}
                ]
            },
            {
                "text": "装作在核对其他账目，极其自然地将其滑入袖管中",
                "outcomes": [
                    {"give_item": "item_void_obsidian_seal", "energy": 0, "hunger": 0, "money": 0, "msg": "流畅的物理转移规避了所有监控。你毫无代价地获取了这件散发着末日压迫感的物品。"},
                    {"give_item": None, "energy": -15, "hunger": 0, "money": -40, "msg": "印章极端的冰冷感导致你手部瞬间痉挛。物品掉落在地被审计员收走，你还承担了遗漏资产的罚款。"}
                ]
            },
            {
                "text": "无视其诡异的雕刻，直接将印章外部镶嵌的纯金基座撬下用于变现",
                "outcomes": [
                    {"give_item": None, "energy": 0, "hunger": 0, "money": 210, "msg": "纯粹的贪婪战胜了对未知的恐惧。纯金基座为你带来了丰厚的现金收入，印章主体被作为废弃物处理。"},
                    {"give_item": None, "energy": -10, "hunger": 0, "money": -30, "msg": "基座与黑曜石之间存在异常坚固的物理咬合。你损坏了工具未能成功，并在烦躁中损失了精力。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "识别出这种雕刻属于记载中关于‘虚假苍穹’的隐喻，通过输入特定的逆向序列解除其磁场锁定",
            "outcomes": [
                {"give_item": "item_void_obsidian_seal", "energy": 0, "hunger": 0, "money": 150, "msg": "隐秘知识的运用让你安全地解除了物理限制。你获取了印章，并顺手截获了保险箱底层的无记名本票。"},
                {"give_item": "item_void_obsidian_seal", "energy": -15, "hunger": 0, "money": -45, "msg": "逆向序列触发了微型的次声波反制。你的听觉系统遭到短暂冲击，耗费了医疗金，但拿走了印章。"}
            ]
        }
    }
],
"corporate_5": [
    {
        "id": "ev_corp5_k1",
        "title": "万人裁员名单",
        "desc": "人力资源副总裁向你提交了一份涉及亚太区五千名基层物流员工的裁员名单。为了让本季度的财报利润率达到董事长设定的绝对指标，你必须在今晚签署这份将五千个家庭推入深渊的文件。",
        "options": [
            {
                "text": "以违反多国劳工法为由，将文件打回要求重新制定三个月的缓冲期预案",
                "outcomes": [
                    {"give_wound": None, "karma": 6, "energy": -20, "hunger": 0, "money": -150, "msg": "你利用程序拖延了裁员的落地。底层员工获得了寻找新工作的喘息时间，但你因未能按时达成指标被扣除了当周的职务津贴。"},
                    {"give_wound": None, "karma": 6, "energy": -40, "hunger": 0, "money": -400, "msg": "董事会对你的抗命极为不满。你面临了严厉的内部问责，支付了巨额的罚款，在极度的疲倦中依然未能阻止最终的裁员。"}
                ]
            },
            {
                "text": "在预算边缘进行微调，试图从高管分红池中挤出一点资金作为底层遣散费",
                "outcomes": [
                    {"give_wound": None, "karma": 6, "energy": 0, "hunger": 0, "money": 0, "msg": "精密的财务调节在不触碰红线的情况下完成了操作。五千人获得了微薄的补偿，你的操作未留下违规痕迹。"},
                    {"give_wound": None, "karma": -8, "energy": 0, "hunger": 0, "money": 100, "msg": "高管团队察觉了你的意图并强行锁死了分红池。你放弃了争取，作为补偿，财务部向你发放了一笔额外的车马费。"}
                ]
            },
            {
                "text": "直接签署名单，并指示法务部利用阴阳合同漏洞拒绝支付任何违约金",
                "outcomes": [
                    {"give_wound": None, "karma": -15, "energy": 0, "hunger": 0, "money": 800, "msg": "你将冷血的资本逻辑贯彻到了极致。财报数据极其亮眼，董事会向你的离岸账户汇入了巨额的期权奖励。"},
                    {"give_wound": None, "karma": -15, "energy": 0, "hunger": 0, "money": 150, "msg": "裁员引发了多地的跨国联合罢工。你虽然完成了签字，但公关危机的处理成本让你的奖金被大幅削减。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "识破董事会仅需‘裁员公告’来拉升股价的真实意图，将员工名义上裁撤实则转入外包壳公司",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 400, "msg": "你用一场数字游戏愚弄了资本市场。股价如期上涨，员工保住了生计，你合规地提取了资本运作的操盘佣金。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 600, "msg": "外包公司在承接后立刻宣布了破产清算。你的瞒天过海依然未能改变既定的毁灭，但你从壳公司的清算中截取了大量现金。"}
            ]
        }
    },
    {
        "id": "ev_corp5_k2",
        "title": "致命的毒资产",
        "desc": "集团旗下的一家化工厂发生严重的有毒物质泄漏，导致周边数十个村庄水源断绝。董事会下达指令，要求你立刻启动该子公司的破产剥离程序，以此切断集团的法律连带责任，将数万名受害者的索赔诉求彻底掐断。",
        "options": [
            {
                "text": "利用私人加密频道，将子公司的真实资产转移路径匿名发送给受害者的集体诉讼律师",
                "outcomes": [
                    {"give_wound": None, "karma": 6, "energy": -25, "hunger": 0, "money": -200, "msg": "你为弱者递上了刺向集团的利刃。资金转移路径的暴露让索赔成为可能，你耗费了大量精力清理发送痕迹，并流失了部分薪酬。"},
                    {"give_wound": None, "karma": 6, "energy": -50, "hunger": 0, "money": -500, "msg": "内网监控捕捉到了数据异常流出。你遭到总部的严密审查，被迫自费疏通关系以洗脱嫌疑，陷入了长期的精神内耗。"}
                ]
            },
            {
                "text": "在破产程序中强行设定一个不可撤销的人道主义医疗基金，作为剥离的前提条件",
                "outcomes": [
                    {"give_wound": None, "karma": 6, "energy": 0, "hunger": 0, "money": 0, "msg": "你在复杂的法理博弈中塞入了一条保障条款。微薄的基金得以成立，你维持了表面上的冷酷与中立。"},
                    {"give_wound": None, "karma": -8, "energy": 0, "hunger": 0, "money": 120, "msg": "董事会直接越过你删除了该条款。破产程序冷酷地执行，你由于并未过分坚持，收取了常规的剥离津贴。"}
                ]
            },
            {
                "text": "完美执行剥离，甚至通过倒签日期的文件，将泄漏发生时的设备所有权转移给一家空壳企业",
                "outcomes": [
                    {"give_wound": None, "karma": -15, "energy": 0, "hunger": 0, "money": 900, "msg": "集团在此次灾难中实现了完美的物理与法律双重隐身。你展现了无底线的清道夫能力，获得了极高的封口与奖赏。"},
                    {"give_wound": None, "karma": -15, "energy": 0, "hunger": 0, "money": 180, "msg": "倒签文件存在细微的格式瑕疵。法务团队介入修补了漏洞，你的操作被评定为不够完美，仅获取了基础奖金。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "拦截集团用于公关此事的黑金账户，将其自动按月化整为零打入受害区域的医疗援助网络",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 500, "msg": "你将罪恶的资金转化为了实质的救赎。公关黑金被悄无声息地洗入民间，你截留了其中的洗钱手续费。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 750, "msg": "黑金账户被海外机构冻结。你利用职务之便伪造了账户被黑客洗劫的假象，将资金彻底私吞，援助网络未收到任何款项。"}
            ]
        }
    },
    {
        "id": "ev_corp5_k3",
        "title": "算法的饲料",
        "desc": "数据科学团队向你演示了一套全新的用户留存算法。该算法通过精准推送引发焦虑、对立与低级欲望的极端内容，能将全亚太区产品的活跃度提升三倍。批准上线意味着对上亿用户进行长期的精神投毒。",
        "options": [
            {
                "text": "利用一票否决权，强令技术部在底层代码中植入强制性的防沉迷与情绪熔断机制",
                "outcomes": [
                    {"give_wound": None, "karma": 6, "energy": -20, "hunger": 0, "money": -180, "msg": "你保住了上亿人的部分认知清醒。代码修改延缓了上线进度，你因违背增长逻辑被削减了年度股票分红。"},
                    {"give_wound": None, "karma": 6, "energy": -45, "hunger": 0, "money": -450, "msg": "技术部向董事会越级投诉了你的阻挠。你被迫接受外部审计团队的调查，耗费了巨额公关费用才保住职位。"}
                ]
            },
            {
                "text": "要求增加长达半年的跨国伦理审查流程，以此无限期搁置该算法的全面部署",
                "outcomes": [
                    {"give_wound": None, "karma": 6, "energy": 0, "hunger": 0, "money": 0, "msg": "繁杂的官僚流程成为抵御恶意的盾牌。算法被困在无尽的文书会议中，你未留下任何直接抗命的把柄。"},
                    {"give_wound": None, "karma": -8, "energy": 0, "hunger": 0, "money": 150, "msg": "董事会下达特批令绕过了所有审查。算法如期上线，你象征性地收取了产品发布的常规分红。"}
                ]
            },
            {
                "text": "全面放行并加大推广预算，彻底释放这种能将人类异化为数据饲料的认知病毒",
                "outcomes": [
                    {"give_wound": None, "karma": -15, "energy": 0, "hunger": 0, "money": 850, "msg": "数据迎来了病态的爆炸式增长。人类的理智在屏幕前被消磨，而你的职位与财富在指标的狂欢中达到了顶峰。"},
                    {"give_wound": None, "karma": -15, "energy": 0, "hunger": 0, "money": 200, "msg": "算法引发了部分国家的监管反弹。虽然产品依然在运营，但高昂的罚款导致你的预期收益被大幅稀释。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "看穿该算法具有自我强化的失控风险，在核心库中植入隐秘的自毁逻辑",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 450, "msg": "算法在达到峰值后触发自毁，逐渐将推送逻辑恢复至无害状态。你利用数据波动的空隙进行了精准的期权做空。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 700, "msg": "自毁逻辑被算法的深度学习机制绕过。投毒依然在持续，你以排查系统漏洞的名义向技术部索取了巨额预算装入私囊。"}
            ]
        }
    },
    {
        "id": "ev_corp5_k4",
        "title": "器官的流转",
        "desc": "在审批一份跨国医疗投资收购案时，你发现目标企业利润极高的‘特殊供体匹配’业务，实际上是建立在某个贫困地区系统性的器官剥削网络之上。文件只需要你的一个电子签名就能合法生效。",
        "options": [
            {
                "text": "中止审批，并将该企业的核心高管名单匿名发送给国际刑警组织的追踪邮箱",
                "outcomes": [
                    {"give_wound": None, "karma": 6, "energy": -25, "hunger": 0, "money": -250, "msg": "正义的执行付出了代价。跨国抓捕打断了收购，你由于项目流产被扣除了当季的所有绩效奖金，并在紧张中耗损了心力。"},
                    {"give_wound": None, "karma": 6, "energy": -40, "hunger": 0, "money": -600, "msg": "暗网的拦截器阻断了你的邮件。你遭到了投资方的严厉警告与罚款，在长期的监听高压下陷入了精神衰弱。"}
                ]
            },
            {
                "text": "以财务模型存在重大瑕疵为由，将该收购案打回重审，暂时避开最终决断",
                "outcomes": [
                    {"give_wound": None, "karma": 6, "energy": 0, "hunger": 0, "money": 0, "msg": "专业借口为你争取了时间。你在不暴露立场的前提下，将罪恶的蔓延向后推迟了数月。"},
                    {"give_wound": None, "karma": -8, "energy": 0, "hunger": 0, "money": 130, "msg": "高层直接指派了另一名董事完成了签字。你未能阻止交易，仅获得了前期尽调的基础辛苦费。"}
                ]
            },
            {
                "text": "闭上眼睛按下确认键，将这份沾满鲜血的投资案变为集团合规的高增长业务",
                "outcomes": [
                    {"give_wound": None, "karma": -15, "energy": 0, "hunger": 0, "money": 950, "msg": "你完全接纳了黑暗的运行法则。医疗版图的扩张为集团带来了惊人的利润，你获得了超乎想象的现金回报。"},
                    {"give_wound": None, "karma": -15, "energy": 0, "hunger": 0, "money": 220, "msg": "收购过程中出现了媒体的局部爆料。你花费了资金进行紧急的舆论压制，导致最终落入手中的奖金大幅缩水。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "入侵剥削网络的数据库，将所有待匹配的受害者生物特征数据永久清零",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 500, "msg": "数据的抹除从物理上瘫痪了整个剥削网络。收购案自然流产，你通过做空该企业的关联股票获取了丰厚收益。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 800, "msg": "数据清零触发了该企业的自毁反击，导致你方服务器受损。你利用修复系统的名义骗取了集团的巨额拨款，剥削网络依然通过纸质备份恢复了运转。"}
            ]
        }
    },
    {
        "id": "ev_corp5_w1",
        "title": "深渊的审计",
        "desc": "为了完成年度风险排查，你必须独自在绝密的终端前审阅一份长达数千页的‘人力损耗账本’。账本记录了亚太区扩张过程中所有被物理或社会性抹杀的生命。随着翻阅，屏幕上滚动的人名与数字逐渐在你视网膜上扭曲成了蠕动的血肉。",
        "options": [
            {
                "text": "每阅读十分钟便切断电源休息，仅抽查大区级别的汇总数据以完成签字",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 100, "msg": "你通过物理隔离保全了自身的理智。合规审计勉强过关，你获得了常规的排查津贴。"},
                    {"give_wound": "w_eq_depersonalization", "energy": 0, "hunger": 0, "money": 50, "msg": "即便只是瞥见汇总的数据，庞大的死亡体量依然穿透了你的心理防线。你在情感抽离的麻木中领取了少量补贴。"}
                ]
            },
            {
                "text": "强迫自己逐行审阅区域明细，确保没有任何可能引发集体诉讼的法律死角",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 350, "msg": "极端的自律让你排除了所有的潜在风险。集团法务部对你的严谨表示赞赏，下发了高额的风险规避奖金。"},
                    {"give_wound": "w_eq_depersonalization", "energy": 0, "hunger": 0, "money": 0, "msg": "直面罪恶的具体细节导致了大脑防御机制的崩溃。你陷入了严重的人格解体，感受不到自身的躯体存在。"}
                ]
            },
            {
                "text": "深入挖掘底层原始数据，将其转化为一套可用于下一次恶意并购的施压模型",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 750, "msg": "你将尸骨提炼成了更锋利的资本武器。极具压迫感的并购模型为你赢得了董事会的惊叹与天文数字的提成。"},
                    {"give_wound": "w_eq_depersonalization", "energy": 0, "hunger": 0, "money": -150, "msg": "试图解析深渊的逻辑让深渊彻底同化了你。你在长期的情感麻木与失眠中不得不支付高昂的精神心理干预费用。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "识破文本排版中隐藏的催眠暗示，使用屏幕朗读软件将其转化为单调的机械音频",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 400, "msg": "技术的转化剔除了文字附带的精神污染。你高效地完成了审计并发现了资金漏洞，获取了内部追回奖励。"},
                {"give_wound": "w_eq_depersonalization", "energy": 0, "hunger": 0, "money": 80, "msg": "机械的合成音在安静的办公室里更显诡异。你在听觉的折磨中产生了一过性的现实抽离，带着轻微的迷惘拿到了报酬。"}
            ]
        }
    },
    {
        "id": "ev_corp5_w2",
        "title": "董事长的来电",
        "desc": "午夜时分，你办公桌上那部从未响过的红色保密专机突然震动。听筒里传来的不是人类的声音，而是一阵扭曲的、带有低频轰鸣的合成音。它下达了一项极其荒谬却又充满毁灭性的做空指令。这种越过理智的压迫感仿佛来自云层之上的雷暴。",
        "options": [
            {
                "text": "垂下视线盯着桌面，像一台机械般记录下所有的指令字符，不进行任何思考",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 120, "msg": "绝对的服从让你避开了高维逻辑的碾压。指令被准确执行，你获得了系统自动划拨的专线响应费。"},
                    {"give_wound": "w_intuition_migraine", "energy": 0, "hunger": 0, "money": 50, "msg": "合成音的低频震动依然干扰了你的脑电波。你感到一阵刺痛的搏动性偏头痛，仅获取了少量操作补偿。"}
                ]
            },
            {
                "text": "强行启动大脑的金融模型，试图解析这种荒谬指令背后的真实市场图谋",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 400, "msg": "你在疯狂的逻辑中找到了一丝现实的缝隙。利用这短暂的理解，你同步操作了个人账户，截获了庞大的收益。"},
                    {"give_wound": "w_intuition_migraine", "energy": 0, "hunger": 0, "money": 0, "msg": "试图用人类的商业逻辑去解析超自然的神谕导致了认知过载。额叶皮层发生异常放电，你在剧烈的头痛中近乎昏厥。"}
                ]
            },
            {
                "text": "接入门路的录音设备，试图捕捉并破解这段音频的真实声纹频率以用于勒索",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 800, "msg": "你成功截取了一段纯粹的权力波动。这份加密频段在暗网的高级掮客手中卖出了难以想象的天价。"},
                    {"give_wound": "w_intuition_migraine", "energy": 0, "hunger": 0, "money": -200, "msg": "录音设备的电磁反馈放大了声音的冲击。你的视觉和听觉中枢遭受了毁灭性的过载，支付了高昂的急救费用。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "意识到这是一种次声波的认知触发器，迅速戴上降噪耳机并切换至实时文本转译模式",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 500, "msg": "物理隔绝完美破解了精神压迫。你冷静地执行了剥离掉污染成分的操作，获得了董事会盲目的高额信任奖金。"},
                {"give_wound": "w_intuition_migraine", "energy": 0, "hunger": 0, "money": 100, "msg": "转译软件在处理某些字符时发生了乱码闪烁。强烈的视觉疲劳诱发了偏头痛发作，你在不适中领取了基本酬劳。"}
            ]
        }
    },
    {
        "id": "ev_corp5_i1",
        "title": "金库底层的祈祷室",
        "desc": "在强制接管一家长期为集团董事会代持海外资产的隐秘信托基金时，你在其地下金库的最深处发现了一间没有任何监控的祈祷室。这里没有离岸账本，只有一个残留着暗红色干涸痕迹的黑色大理石祭坛，正中央供奉着一尊盲目天使青铜圣像。审计流水显示，集团高层每年都会向该处转移一笔庞大到极不合理的‘信仰折损费’。",
        "options": [
            {
                "text": "用厚重的财务审计夹将其层层包裹，避开随行法务的视线塞进自己的公文包",
                "outcomes": [
                    {"give_item": "item_blind_angel_icon", "energy": -15, "hunger": 0, "money": -30, "msg": "压抑的宗教氛围让你在掩盖动作时感到阵阵心悸。你因处理现场过慢被扣除了部分效率奖金，但成功将这尊圣像带出。"},
                    {"give_item": "item_blind_angel_icon", "energy": -30, "hunger": 0, "money": -70, "msg": "金库的重量感应门捕捉到了微小的异常。你花费了高昂的代价打点安保主管以抹除出入记录，在极度的疲惫中保住了物品。"}
                ]
            },
            {
                "text": "装作它只是一件普通的艺术镇纸摆件，光明正大地拿在手里走出金库",
                "outcomes": [
                    {"give_item": "item_blind_angel_icon", "energy": 0, "hunger": 0, "money": 0, "msg": "绝对冷酷的心理素质骗过了所有人。你将这件带有末日压迫感的宗教物品顺理成章地带回了办公室。"},
                    {"give_item": None, "energy": -15, "hunger": 0, "money": -40, "msg": "圣像底部的金属棱角划破了你的掌心。你在吃痛下将其失手掉落，物品被法务团队以固定资产名义收缴，你还承担了遗漏盘点的罚款。"}
                ]
            },
            {
                "text": "无视圣像本身，直接呼叫外包施工队，将大理石祭坛上镶嵌的纯银十字架暴力剥离变现",
                "outcomes": [
                    {"give_item": None, "energy": 0, "hunger": 0, "money": 210, "msg": "纯粹的资本贪婪战胜了对未知的敬畏。高纯度的白银为你换取了一笔极为可观的财富，圣像被当做废料处理。"},
                    {"give_item": None, "energy": -10, "hunger": 0, "money": -30, "msg": "暴力拆卸触发了祭坛内部的强酸防盗机制。你放弃了拆解，并支付了施工队的工伤赔偿与洗涤费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "识别出祭坛底座排列的诺斯底异端符号，按照逆向顺序踩踏地砖，解除了重力警报锁",
            "outcomes": [
                {"give_item": "item_blind_angel_icon", "energy": 0, "hunger": 0, "money": 150, "msg": "对隐秘知识的破解让你安全越过了物理防线。你拿到了圣像，并顺手截获了祭坛暗格中的无记名债券。"},
                {"give_item": "item_blind_angel_icon", "energy": -15, "hunger": 0, "money": -45, "msg": "逆向序列引发了室内的气压骤降。你的耳膜遭受了短暂的物理冲击，耗费了医疗金进行检查，但成功带出了圣像。"}
            ]
        }
    }
],

"intuition_5": [
    {
        "id": "ev_int5_k1",
        "title": "特效药的截流",
        "desc": "某种致命流感的特效药在黑市上价格飙升。你通过物流控制囤积了该市八成的货源。一家儿童专科医院的采购代表找上门，请求按原价收购这批救命药，否则库存耗尽将引发大规模的重症衰竭。",
        "options": [
            {
                "text": "以低于黑市的平价将库存定向释放给该医院的药房",
                "outcomes": [
                    {"give_wound": None, "karma": 6, "energy": -5, "hunger": 0, "money": -25, "msg": "平价释放阻断了利润空间。你承担了差价损失并消耗了精力进行物流调配，但药物合规地进入了病房。"},
                    {"give_wound": None, "karma": 6, "energy": -10, "hunger": 0, "money": -85, "msg": "黄牛在半路拦截并抢购了部分平价药。你损失了巨额的潜在利润，且仅有部分药物真正抵达了医院。"}
                ]
            },
            {
                "text": "释放一半库存给医院，保留另一半在黑市继续竞价",
                "outcomes": [
                    {"give_wound": None, "karma": 6, "energy": 0, "hunger": 0, "money": 0, "msg": "折中的分配策略维持了资金的平衡。你满足了最低的医疗需求，未产生额外的财务损耗。"},
                    {"give_wound": None, "karma": -8, "energy": 0, "hunger": 0, "money": 35, "msg": "医院拒绝了配额并向上级申请了行政干预。你被迫将剩余份额以低价抛售，仅获取了少量差价。"}
                ]
            },
            {
                "text": "拒绝请求，将全部库存锁定并通知下游代理商准备以最高价出货",
                "outcomes": [
                    {"give_wound": None, "karma": -15, "energy": 0, "hunger": 0, "money": 170, "msg": "极端的囤积制造了市场的恐慌。代理商以十倍的价格吃下了库存，你的账户迎来了暴涨。"},
                    {"give_wound": None, "karma": -15, "energy": 0, "hunger": 0, "money": 50, "msg": "监管机构出台了临时的限价指令。你的高价出货被迫中止，仅获取了限价范围内的微薄利润。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "识破该代表实为黄牛伪装，将其信息提交给内网黑名单并直接对接医院总机",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 110, "msg": "你粉碎了中间商的骗局。药物以合理的溢价直供医院，你不仅救了人，还获取了一笔丰厚的大宗直销款。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 200, "msg": "你以揭发为筹码反向勒索了该黄牛。你将货物高价卖给了他，资金入账，医院的请求被彻底无视。"}
            ]
        }
    },
    {
        "id": "ev_int5_k2",
        "title": "沉海的蛋白块",
        "desc": "一艘满载廉价合成蛋白块的走私船被水警拦截。这些物资是下城区贫民窟度过寒冬的基础口粮。船长发来密电，要求你动用资金疏通关系，否则只能将货物沉海以销毁走私证据。",
        "options": [
            {
                "text": "自掏腰包支付巨额的‘疏通费’，确保这批口粮顺利靠岸",
                "outcomes": [
                    {"give_wound": None, "karma": 6, "energy": -5, "hunger": 0, "money": -30, "msg": "你利用地下钱庄完成了资金转移。口粮进入了下城区的分销网络，你承受了账面上的净亏损。"},
                    {"give_wound": None, "karma": 6, "energy": -15, "hunger": 0, "money": -90, "msg": "疏通环节遭遇了额外的勒索。你被迫支付了远超预期的资金才保下船只，元气大伤。"}
                ]
            },
            {
                "text": "联系水警进行谈判，提出以缴纳部分罚款的形式合法化一半的货物",
                "outcomes": [
                    {"give_wound": None, "karma": 6, "energy": 0, "hunger": 0, "money": 0, "msg": "法律与灰色的妥协达成了平衡。一半的蛋白块进入了市场，你的资金链未受到冲击。"},
                    {"give_wound": None, "karma": -8, "energy": 0, "hunger": 0, "money": 40, "msg": "谈判破裂导致货物被全部罚没。你利用提前做空蛋白块相关指数的手段，对冲获取了少量现金。"}
                ]
            },
            {
                "text": "命令船长立刻将低价值的蛋白块全部沉海，仅保留高溢价的违禁品",
                "outcomes": [
                    {"give_wound": None, "karma": -15, "energy": 0, "hunger": 0, "money": 180, "msg": "冷酷的止损策略保全了核心利益。贫民窟失去了口粮，而你通过高价违禁品赚取了暴利。"},
                    {"give_wound": None, "karma": -15, "energy": 0, "hunger": 0, "money": 55, "msg": "沉海动作未能完全掩盖痕迹。船只靠岸后遭到罚款，你仅能从剩余的货物中榨取极少的利润。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "捕捉到水警真实的行动目标是另一艘黑帮运枪船，将坐标转移以解围",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 120, "msg": "情报的操控让走私船兵不血刃地靠岸。口粮得以保留，你还截获了黑帮转移资产时的部分过路费。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 210, "msg": "你将水警的情报高价卖给了黑帮。黑帮成功撤离，走私船却成为了替罪羊，你在混乱中获取了巨额情报费。"}
            ]
        }
    },
    {
        "id": "ev_int5_k3",
        "title": "底层的抵押",
        "desc": "下游的一个二级分销商资金链断裂，无法支付上个月的工业滤水器货款。他提出用自己居住的破旧仓库和仅剩的库存作为抵押。一旦强制清算，他的家庭将流落街头。",
        "options": [
            {
                "text": "签署三个月的无息展期协议，并免除其当月的滞纳金",
                "outcomes": [
                    {"give_wound": None, "karma": 6, "energy": -8, "hunger": 0, "money": -35, "msg": "你通过财务系统的调账赋予了宽限期。分销商保住了居所，你耗费了管理权限并承受了回款损失。"},
                    {"give_wound": None, "karma": 6, "energy": -20, "hunger": 0, "money": -95, "msg": "展期导致上游供应商对你发起了罚款通告。你替他承受了信用的降级与大额资金的流失。"}
                ]
            },
            {
                "text": "接收剩余的滤水器库存抵债，放弃对仓库的强制查封",
                "outcomes": [
                    {"give_wound": None, "karma": 6, "energy": 0, "hunger": 0, "money": 0, "msg": "部分清偿止住了账面的恶化。分销商失去了货物但保住了住所，你维持了基础的收支。"},
                    {"give_wound": None, "karma": -8, "energy": 0, "hunger": 0, "money": 45, "msg": "回收的滤水器大多存在损坏。你在二手市场低价折现，仅换回了极少量的现金。"}
                ]
            },
            {
                "text": "立刻启动强制执行程序，连同仓库与库存一并低价拍卖变现",
                "outcomes": [
                    {"give_wound": None, "karma": -15, "energy": 0, "hunger": 0, "money": 190, "msg": "资本的胃口吞噬了底层的残骸。强制拍卖迅速回笼了资金，你获得了高额的坏账处置提成。"},
                    {"give_wound": None, "karma": -15, "energy": 0, "hunger": 0, "money": 60, "msg": "分销商在绝望中烧毁了部分库存。拍卖所得大幅缩水，你仅收回了刚及成本的资金。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "查出他手中握有一份与大型水厂的隐秘供货合同，强制其将合同转移给你以抵消债务",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 130, "msg": "商业杠杆的置换免除了他的破产危机。你接手了优质合同并取得了长期分红，债务被合理抹平。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 220, "msg": "你强行兼并了合同并依然清算了仓库。极其冷血的双重收割让你的财富暴增，底层商人彻底失去了一切。"}
            ]
        }
    },
    {
        "id": "ev_int5_k4",
        "title": "毒性添加剂",
        "desc": "你低价吃进的一批合成食用油被查出含有微量的神经毒性添加剂。下城区的几个大型廉价快餐连锁店正在疯狂催货。长期食用这种油会导致底层劳工出现慢性的神经认知退化。",
        "options": [
            {
                "text": "支付高昂的违约金取消订单，并自费安排这批毒油的无害化销毁",
                "outcomes": [
                    {"give_wound": None, "karma": 6, "energy": -10, "hunger": 0, "money": -40, "msg": "你切断了毒物流入底层的通道。违约与销毁的账单让你的资金池大出血，精力也随之枯竭。"},
                    {"give_wound": None, "karma": 6, "energy": -25, "hunger": 0, "money": -100, "msg": "快餐连锁店以欺诈为由向你发起了诉讼。你在应对官司中付出了极其惨痛的财务与精力代价。"}
                ]
            },
            {
                "text": "拖延交货时间，暗中购入干净的食用油进行稀释，直到毒性降至检测线以下",
                "outcomes": [
                    {"give_wound": None, "karma": 6, "energy": 0, "hunger": 0, "money": 0, "msg": "稀释操作规避了急性的健康风险。你完成了交货，在购买新油与回款之间达成了收支平衡。"},
                    {"give_wound": None, "karma": -8, "energy": 0, "hunger": 0, "money": 50, "msg": "稀释过程导致交期严重延误。买方扣除了大部分尾款，你仅收到了微薄的预付定金。"}
                ]
            },
            {
                "text": "无视长远的神经损伤，加收一笔‘加急通关费’后直接将毒油全数发往快餐店",
                "outcomes": [
                    {"give_wound": None, "karma": -15, "energy": 0, "hunger": 0, "money": 200, "msg": "你将底层的健康转化为纯粹的数字。加急费与货款同时入账，你完成了一次极其恶劣的高利润出货。"},
                    {"give_wound": None, "karma": -15, "energy": 0, "hunger": 0, "money": 65, "msg": "快餐店私下重新检测并发现了毒性。他们以此为把柄强行压价，你只能以极低的价格抛售了这批货。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "利用毒性检测报告，反向勒索上游的黑心制造厂，要求其提供永久的高额折扣",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 140, "msg": "你通过勒索迫使制造厂回收了毒油并换发了合格品。你不仅解决了危机，还确立了长期的低价供应渠道。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 230, "msg": "制造厂支付了巨额封口费让你闭嘴。你收下黑钱后依然将毒油发给了下游，完成了双向的利润榨取。"}
            ]
        }
    },
    {
        "id": "ev_int5_w1",
        "title": "暴动的仓库",
        "desc": "合成肉短缺的恐慌蔓延至街头。几百名绝望的下城区居民冲破了你所在的物流中转站大门，试图哄抢内部囤积的高级营养液。你正在现场核对账目，人群已经涌入了前坪。",
        "options": [
            {
                "text": "立刻退入防爆保安亭反锁大门，呼叫企业防暴警察并等待救援",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 40, "msg": "保安亭隔离了物理冲击。你在警察抵达后清点了少量丢失的货物，挽回了基础的止损费。"},
                    {"give_wound": "w_health_contusion", "energy": 0, "hunger": 0, "money": 15, "msg": "暴民在关闭前短暂地冲入了保安亭。你遭受了乱棍的殴打，带着皮下血肿和微弱的结账款熬过了暴动。"}
                ]
            },
            {
                "text": "冲向控制台手动降下主隔离防爆门，将绝大部分高价值库存封死在内区",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 90, "msg": "果断的操作保护了核心资产。暴民洗劫了外围后散去，公司因你保全了库存下发了防损奖励。"},
                    {"give_wound": "w_health_contusion", "energy": 0, "hunger": 0, "money": 0, "msg": "你在降下防爆门时遭遇了人群的踩踏与推搡。深层软组织出现大面积挫伤，防线勉强建立。"}
                ]
            },
            {
                "text": "拔出高压电击棍死守通道，正面硬抗人群以确保没有任何物资流失",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 190, "msg": "极端的武力震慑让人群产生了退缩。你单枪匹马守住了通道，获得了令人眼红的巨额物资保全提成。"},
                    {"give_wound": "w_health_contusion", "energy": 0, "hunger": 0, "money": -30, "msg": "你被愤怒的暴民彻底淹没。身体多处遭到重击，不仅物资被洗劫一空，还被迫支付了高昂的急救费用。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "认出带头的暴民实为敌对帮派伪装，当场向其账户汇入一笔买路钱将其引开",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 160, "msg": "资本的交易化解了物理危机。帮派带人撤退，你完好无损地保住了仓库，并在事后获取了全额安保奖金。"},
                {"give_wound": "w_health_contusion", "energy": 0, "hunger": 0, "money": 25, "msg": "帮派收了钱却故意纵容手下对你进行了报复性殴打。你在钝痛中看着他们离开，获得了部分理赔金。"}
            ]
        }
    },
    {
        "id": "ev_int5_w2",
        "title": "静默的做账",
        "desc": "面对突如其来的税务稽查，你必须在没有自然光与通讯信号的地下机房内，连续四十八小时对数十个海外离岸账户的物流对冲数据进行深度伪造。",
        "options": [
            {
                "text": "只修改最表层的流水逻辑，对深层的资金漏洞抱有侥幸心理",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 45, "msg": "低强度的修改保全了你的精力。稽查暂时被蒙混过关，你获得了基础的加班清算费。"},
                    {"give_wound": "w_intuition_insomnia", "energy": 0, "hunger": 0, "money": 20, "msg": "对潜在暴露的恐惧破坏了你的神经递质。即使工作量不大，你依然陷入了持续的失眠与神经衰弱。"}
                ]
            },
            {
                "text": "通过大量摄入浓缩咖啡，强行保持清醒重写一级总账本",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 100, "msg": "高压作账完成了核心掩盖。你成功度过了稽查危机，财务部向你下发了高额的平账奖励。"},
                    {"give_wound": "w_intuition_insomnia", "energy": 0, "hunger": 0, "money": 0, "msg": "咖啡因与幽闭环境彻底摧毁了睡眠节律。你在任务结束后无法进入深度睡眠，日间感知极度迟钝。"}
                ]
            },
            {
                "text": "注射高强度的神经刺激剂，以超越极限的状态将所有账户的历史记录完美覆写",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 210, "msg": "机器般的专注力创造了完美的假账。你将集团从毁灭边缘拉回，获取了天文数字的危机处理奖金。"},
                    {"give_wound": "w_intuition_insomnia", "energy": 0, "hunger": 0, "money": -40, "msg": "刺激剂的反噬摧枯拉朽。中枢神经陷入了病理性的亢奋，你支付了高昂的精神干预费用，陷入了彻夜的清醒折磨。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "在暗网部署自动数据清洗蠕虫，让代码代替人工在后台进行静默擦除",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 170, "msg": "技术替代了肉体消耗。蠕虫完美地抹除了痕迹，你以极低的损耗换取了高额的保密分红。"},
                {"give_wound": "w_intuition_insomnia", "energy": 0, "hunger": 0, "money": 30, "msg": "蠕虫运行时的代码闪烁引发了视觉性神经压迫。你的脑电波受到干扰，带着轻微的失眠症状拿到了酬劳。"}
            ]
        }
    },
    {
        "id": "ev_int5_i1",
        "title": "盲拍的集装箱",
        "desc": "你通过黑市盲拍买下了一个从深海打捞上来的废弃集装箱。在生锈的工业废料深处，你发现了一个铅制的密封盒。里面装着一件布满铜绿的古董星盘。它雕刻的星象轨迹与现代常识完全相悖，却散发着一种令人战栗的冰冷震颤，仿佛来自穹顶之上的某种凝视。",
        "options": [
            {
                "text": "将其重新用防辐射材料包裹，通过私人渠道隐秘地偷运回自己的住处",
                "outcomes": [
                    {"give_item": "item_broken_brass_astrolabe", "energy": -10, "hunger": 0, "money": -20, "msg": "你在搬运时感到了深层的精神压迫。物流费用消耗了部分资金，但你成功将这件透着末日气息的物品带出。"},
                    {"give_item": "item_broken_brass_astrolabe", "energy": -25, "hunger": 0, "money": -60, "msg": "私人渠道的中间人察觉了物品的异样并进行了勒索。你花费了高昂的代价封口，在极度疲惫中保留了星盘。"}
                ]
            },
            {
                "text": "将其藏在一箱毫无价值的废金属中，亲自驾驶货车穿过海关检查站",
                "outcomes": [
                    {"give_item": "item_broken_brass_astrolabe", "energy": 0, "hunger": 0, "money": 0, "msg": "普通的掩护骗过了物理探测器。你毫无波澜地穿过了关卡，获取了这件古老的异端造物。"},
                    {"give_item": None, "energy": -15, "hunger": 0, "money": -35, "msg": "海关扫描仪因星盘的未知辐射发生了短路停机。物品被当作危险不明物强制没收，你被处以行政罚款。"}
                ]
            },
            {
                "text": "立刻联系黑市上的古董走私商，将整个集装箱连同铅盒原地倒卖",
                "outcomes": [
                    {"give_item": None, "energy": 0, "hunger": 0, "money": 160, "msg": "你拒绝了对未知的探索，选择了落袋为安。走私商支付了高昂的收购价，你的资金池得到了极大补充。"},
                    {"give_item": None, "energy": -10, "hunger": 0, "money": -30, "msg": "走私商在看到星盘后陷入了极度的恐慌并拒绝交易。你浪费了宝贵的时间，并支付了集装箱的滞留费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "阅读打捞日志，发现这件物品正被某个极端教派搜寻，将日志卖给敌对教派而截留物品",
            "outcomes": [
                {"give_item": "item_broken_brass_astrolabe", "energy": 0, "hunger": 0, "money": 130, "msg": "你在神秘学派的博弈中渔翁得利。情报的倒卖为你带来了可观的现金，星盘也被你安全隐匿。"},
                {"give_item": "item_broken_brass_astrolabe", "energy": -20, "hunger": 0, "money": -45, "msg": "情报交易引发了短暂的物理追踪。你在反侦察的驾驶中耗费了大量心力，支付了车辆伪装费后保住了物品。"}
            ]
        }
    }
],
"eq_5": [
    {
        "id": "ev_eq5_k1",
        "title": "养老金的风投",
        "desc": "一位刚卖掉唯一房产的退休教师来到会所，准备将毕生积蓄投入你推销的‘海外医疗风投基金’。按照底层的财务模型，这笔钱注定会在下个月的暴雷中灰飞烟灭。",
        "options": [
            {
                "text": "委婉拒绝，暗示该产品面临极高波动，不适合抗风险能力极低的养老资金",
                "outcomes": [
                    {"give_wound": None, "karma": 6, "energy": -5, "hunger": 0, "money": -20, "msg": "你通过专业话术阻断了交易。老人带着资金离开，你失去了高额的提成，但守住了一丝残存的底线。"},
                    {"give_wound": None, "karma": 6, "energy": -10, "hunger": 0, "money": -150, "msg": "上级在监控中察觉了你的劝退行为。你面临了严厉的内部罚款，部门的整体资源分配权限也被大幅削减。"}
                ]
            },
            {
                "text": "转移话题，向其推荐另一款保本但收益极低、抽水极少的常规理财产品",
                "outcomes": [
                    {"give_wound": None, "karma": 6, "energy": 0, "hunger": 0, "money": 0, "msg": "降级的投资方案避开了致命的资金盘。交易平稳达成，你未在合规层面上留下任何破绽。"},
                    {"give_wound": None, "karma": -8, "energy": 0, "hunger": 0, "money": 30, "msg": "老人被极高的虚假回报率蒙蔽，坚决要求购买风投基金。你顺水推舟完成了签约，收取了基础的手续费。"}
                ]
            },
            {
                "text": "运用极限的销售话术，当场促成签约并诱导其追加房产抵押杠杆",
                "outcomes": [
                    {"give_wound": None, "karma": -15, "energy": 0, "hunger": 0, "money": 350, "msg": "资金盘的胃口吞噬了底层人的一生。杠杆拉满了交易额，你的离岸账户中汇入了惊人的高额佣金。"},
                    {"give_wound": None, "karma": -15, "energy": 0, "hunger": 0, "money": 50, "msg": "超大额的跨行转账触发了银行的反洗钱拦截。交易被迫中止，你仅从定金中提取了微薄的分红。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "看穿她是为了给重病孙子治病才铤而走险，利用内部权限为其匹配真实的慈善基金",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 80, "msg": "真实的救助替代了虚假的骗局。基金会通过了审核，你在合规的法务流程中截留了一笔服务清算费。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 150, "msg": "慈善基金的排队遥遥无期。你无缝切换回风投推销模式，拿走了她的卖房款作为自己的业绩。"}
            ]
        }
    },
    {
        "id": "ev_eq5_k2",
        "title": "吹哨的分析师",
        "desc": "一名良心未泯的初级分析师发现了资金盘的底层逻辑漏洞，准备向证监会实名举报。你的上级要求你彻底‘处理’掉这个麻烦，手段与预算均无限制。",
        "options": [
            {
                "text": "私下为其购买一张出国的单程机票，并销毁其留在公司服务器里的所有证据",
                "outcomes": [
                    {"give_wound": None, "karma": 6, "energy": -5, "hunger": 0, "money": -40, "msg": "你利用海外渠道完成了人员的物理隔离。举报未能发生，你垫付了部分转移资金。"},
                    {"give_wound": None, "karma": 6, "energy": -10, "hunger": 0, "money": -180, "msg": "公司内控部门追踪到了机票的购买路径。你不得不花费天价的公关费与封口费来洗脱自身的反叛嫌疑。"}
                ]
            },
            {
                "text": "假装配合上级，实则故意在监控死角向该分析师透露公司的围剿计划",
                "outcomes": [
                    {"give_wound": None, "karma": 6, "energy": 0, "hunger": 0, "money": 0, "msg": "隐晦的暗示起到了作用。分析师主动销声匿迹，你以目标失踪为由向上级交差。"},
                    {"give_wound": None, "karma": -8, "energy": 0, "hunger": 0, "money": 35, "msg": "分析师未听懂暗示而被安保部门截获。你作为旁观者签署了保密协议，领取了常规的维稳津贴。"}
                ]
            },
            {
                "text": "邀请其前往高端酒局，在酒水中加入违禁的神经破坏药物，彻底摧毁其认知能力",
                "outcomes": [
                    {"give_wound": None, "karma": -15, "energy": 0, "hunger": 0, "money": 360, "msg": "完美的物理抹杀。分析师被送往了封闭式精神病院，集团向你下发了无上限的封口与奖赏资金。"},
                    {"give_wound": None, "karma": -15, "energy": 0, "hunger": 0, "money": 60, "msg": "药物剂量误差导致现场出现了剧烈的生理排斥反应。你耗费了大量资金压制负面新闻，最终收益寥寥。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读取上级同样准备转移资产跑路的恐慌，协助分析师将举报材料精确投递给上级的死对头",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 120, "msg": "高层的权力倾轧成为了最好的保护伞。分析师得以安全脱身，你从另一派系的接管资金中抽取了红利。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 180, "msg": "死对头仅仅利用材料勒索了你的上级便达成和解。你顺势介入了这笔肮脏的交易，截获了一笔沉默资金。"}
            ]
        }
    },
    {
        "id": "ev_eq5_k3",
        "title": "崩塌的资金链",
        "desc": "庞氏骗局的下游资金池出现深度断裂，几名倾家荡产的暴发户带着自制的汽油燃烧瓶堵在会所门口，要求立刻赎回本金，否则拉所有人同归于尽。",
        "options": [
            {
                "text": "避开外围安保，从后门偷偷送出几份高管们截留的真实海外资产凭证以平息事态",
                "outcomes": [
                    {"give_wound": None, "karma": 6, "energy": -5, "hunger": 0, "money": -30, "msg": "实质性的资产转让稳住了即将失控的人群。你交出了底牌，暂时化解了致命的物理威胁。"},
                    {"give_wound": None, "karma": 6, "energy": -10, "hunger": 0, "money": -160, "msg": "高管团队发现了你私自挪用保命资产的行为。你的个人账户被内部冻结，承受了极大的财务反噬。"}
                ]
            },
            {
                "text": "伪装成同样被骗的受害者混入其中，暗中切断他们手中的打火机点火阀",
                "outcomes": [
                    {"give_wound": None, "karma": 6, "energy": 0, "hunger": 0, "money": 0, "msg": "物理威胁在源头被隐秘解除。安保随后无血压制了人群，你抽身回到了安全的办公区。"},
                    {"give_wound": None, "karma": -8, "energy": 0, "hunger": 0, "money": 40, "msg": "伪装暴露，你被迫向警方指认了带头者的身份以求自保。你获取了警方发放的极少量线人费。"}
                ]
            },
            {
                "text": "启动会所的最高级防御隔离门，并呼叫黑帮势力对外围进行无差别的暴力清场",
                "outcomes": [
                    {"give_wound": None, "karma": -15, "energy": 0, "hunger": 0, "money": 380, "msg": "极端的暴力震慑碾碎了讨债者。外围被清理得一干二净，主理人对你的铁腕决策下发了巨额赏金。"},
                    {"give_wound": None, "karma": -15, "energy": 0, "hunger": 0, "money": 70, "msg": "暴力清场被路人拍下并引发了舆论关注。你不得不支出大笔资金雇佣水军进行洗地，收益大幅缩水。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "识破领头者实际上是被另一家诈骗机构雇佣来演戏的混混，直接抛出双倍价格让其反戈",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 130, "msg": "金钱瓦解了虚假的暴动。混混们当场指认了雇主，你通过起诉对方的名誉侵权获得了高昂的赔偿金。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 190, "msg": "混混收下双倍资金后依然在门口进行表演。你果断切断谈判并利用警力驱散，截留了剩余的公关预算。"}
            ]
        }
    },
    {
        "id": "ev_eq5_k4",
        "title": "敲诈的探员",
        "desc": "一名负责反洗钱调查的底层探员找到了你的住所。他由于身患绝症急需用钱，提出只要你支付一笔高昂的封口费，他就将针对你的调查卷宗彻底销毁。",
        "options": [
            {
                "text": "拒绝进行肮脏的交易，并劝说其前往正规的重症救助机构申请援助",
                "outcomes": [
                    {"give_wound": None, "karma": 6, "energy": -5, "hunger": 0, "money": -20, "msg": "你拒绝了受胁迫的交易。出于人道，你匿名捐赠了少量的医疗资金，维持了自身的底线。"},
                    {"give_wound": None, "karma": 6, "energy": -10, "hunger": 0, "money": -150, "msg": "探员在死前将你的部分边缘卷宗上传至了公开网络。你的次级账户遭到冻结，造成了显著的资金流失。"}
                ]
            },
            {
                "text": "模糊地拖延时间，既不付钱也不拒绝，试图将其熬到自然死亡",
                "outcomes": [
                    {"give_wound": None, "karma": 6, "energy": 0, "hunger": 0, "money": 0, "msg": "拖延战术奏效。探员在极度的病痛中离世，卷宗未能被触发，你没有付出任何实质性代价。"},
                    {"give_wound": None, "karma": -8, "energy": 0, "hunger": 0, "money": 30, "msg": "探员将卷宗的冰山一角卖给了八卦小报。你向记者支付了买断费平息了事件，仅剩下极少的备用金。"}
                ]
            },
            {
                "text": "支付封口费，并在交接卷宗时安排人手将其伪装成病发身亡以绝后患",
                "outcomes": [
                    {"give_wound": None, "karma": -15, "energy": 0, "hunger": 0, "money": 350, "msg": "死人才能永远保守秘密。威胁被彻底且冷酷地抹除，集团报销了你的所有开销并附赠了巨额红利。"},
                    {"give_wound": None, "karma": -15, "energy": 0, "hunger": 0, "money": 50, "msg": "现场的伪装留下了微小的瑕疵。你耗费了几乎所有的佣金打点法医体系，最终所剩无几。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "读出他并未掌握核心证据，只是在绝望中进行盲目诈唬，反向提供一份虚假账目让其去领赏",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 100, "msg": "信息战的碾压。探员拿着虚假数据换取了官方赏金，你保全了真实的资金网，并截取了官方的信息悬赏。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 160, "msg": "官方识破了虚假账目。但在对方调查停滞的空档，你已经完成了相关做空操作，赚取了大量现金。"}
            ]
        }
    },
    {
        "id": "ev_eq5_w1",
        "title": "跨国的清道夫",
        "desc": "资金盘背后的跨国洗钱集团派来了一名毫无痛觉的清道夫。他带着枪械进入你的办公室，要求你立刻上交所有高净值客户的真实身份数据库，以便进行下一轮的物理绑架与敲诈。",
        "options": [
            {
                "text": "以数据库正在进行加密碎化为由，拖延上交时间并缓慢备份",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 40, "msg": "你通过技术借口争取了安全转移资产的时间。最终上交数据后，你获取了微薄的延时配合费。"},
                    {"give_wound": "w_eq_moral_injury", "energy": 0, "hunger": 0, "money": 15, "msg": "清道夫将你的头部狠狠砸向桌面以加快进度。严重的物理震荡伴随着负罪感，诱发了持续的神经紊乱。"}
                ]
            },
            {
                "text": "启动预设的假数据库，将伪造的客户名单递交给清道夫",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 120, "msg": "诱饵名单满足了对方的胃口。你保护了真实的客源，并从集团内部获取了一笔合规奖励金。"},
                    {"give_wound": "w_eq_cognitive_dissonance", "energy": 0, "hunger": 0, "money": -20, "msg": "清道夫识破了数据伪造。你承受了长达数小时的高压心理折磨，认知防线出现崩塌，并支付了医疗费用。"}
                ]
            },
            {
                "text": "毫无保留地交出核心数据，并主动提供几名防备最薄弱的富豪住址",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 260, "msg": "绝对的冷血换来了黑金集团的赏识。你在后续的绑架勒索中分得了一杯极其丰厚的羹。"},
                    {"give_wound": "w_eq_moral_injury", "energy": 0, "hunger": 0, "money": -40, "msg": "其中一名富豪的安保团队进行了反向追杀。你在极度恐慌中耗费巨资雇佣保镖，深陷长期的道德与生存焦虑。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "感知到清道夫脑内的植入式控制芯片频率，启动桌面下的高频干扰器令其短暂瘫痪",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 180, "msg": "科技压制解除了物理威胁。你在其瘫痪期间抹除了本地服务器，并直接转移了他卡内的行动经费。"},
                {"give_wound": "w_eq_cognitive_dissonance", "energy": 0, "hunger": 0, "money": 30, "msg": "干扰器引发了剧烈的次声波反噬。你在电磁冲击下产生了严重的解离感，带着轻微的精神创伤拿走了部分资金。"}
            ]
        }
    },
    {
        "id": "ev_eq5_w2",
        "title": "深夜的审讯",
        "desc": "几名身份不明的联合审计员在深夜将你堵在隔音会议室。他们使用非法的测谎类精神药物与高压频闪灯让人处于崩溃边缘，要求你供出资金盘幕后真正的主理人名单与离岸密钥。",
        "options": [
            {
                "text": "紧闭双眼，利用冥想技巧强行降低心率以抵抗药物的吐真效果",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 45, "msg": "极端的生理控制让你熬过了审讯。对方一无所获地撤退，公司随后向你下发了高危应对补偿。"},
                    {"give_wound": "w_eq_cognitive_dissonance", "energy": 0, "hunger": 0, "money": 10, "msg": "频闪灯的穿透力依然撕裂了你的视网膜屏障。强烈的致幻感让你分不清现实与拷问，仅获得极少的补偿。"}
                ]
            },
            {
                "text": "抛出几名早已被架空的替罪羊高管名字，试图转移审计视线",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 110, "msg": "虚假的情报满足了审计组的指标。你成功转移了致命的威胁，并因此获得了主理人的资金嘉奖。"},
                    {"give_wound": "w_eq_moral_injury", "energy": 0, "hunger": 0, "money": 0, "msg": "药物作用让你在指认时产生了强烈的恐怖幻觉。背叛行为带来的深层心理冲突引发了急性应激障碍。"}
                ]
            },
            {
                "text": "在药物作用下彻底放弃抵抗，配合他们从内部瓦解公司的底层架构",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 230, "msg": "你顺势摧毁了整个诈骗财团。作为关键的内部污点证人，你获得了豁免权与极其高昂的官方线人奖励。"},
                    {"give_wound": "w_eq_cognitive_dissonance", "energy": 0, "hunger": 0, "money": -50, "msg": "财团的死亡开关察觉到了入侵。刺耳的神经阻断音频在室内爆响，你在听觉过载中支付了昂贵的急救费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "识别出他们衣服上属于另一家诈骗财团的暗纹，反向承诺为其提供内部的并购接口",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 190, "msg": "你在两股黑暗势力的夹缝中促成了并购。审讯变成了谈判，你带着巨额的居间人回扣全身而退。"},
                {"give_wound": "w_eq_moral_injury", "energy": 0, "hunger": 0, "money": 25, "msg": "药物让你在谈判中感受到了生理性的极度作呕。你在强烈的认知排斥中达成了交易，获取了少量抽成。"}
            ]
        }
    },
    {
        "id": "ev_eq5_i1",
        "title": "茶室里的残局",
        "desc": "在清算一位因资金盘崩盘而跳楼的私募大佬的私人茶室时，你在其厚重的红木茶台暗格中发现了这枚无眼玉观音。茶台上散落着他生前凌乱的绝笔：‘根本没有市场周期……我们在巨大的磨盘里，而上面那个白色的影子正闭着眼睛享受碾碎的声音。’整个茶室弥漫着令人窒息的血腥味与某种古怪的异香。",
        "options": [
            {
                "text": "用隔绝静电的物证袋将其严密包裹，无视其散发的恶寒塞进大衣口袋",
                "outcomes": [
                    {"give_item": "item_eyeless_jade_guanyin", "energy": -10, "hunger": 0, "money": -20, "msg": "你强忍着生理上的不适将其带出。繁琐的包装与谨慎的动作耗费了时间，你被扣除了部分清场津贴，但成功获取了这件透着诡异气息的玉器。"},
                    {"give_item": "item_eyeless_jade_guanyin", "energy": -25, "hunger": 0, "money": -60, "msg": "物证袋无法隔绝那种直刺大脑的坠落感。你在离开时因强烈的眩晕摔倒在楼梯上，支付了高昂的急救费用，在精神极度紧绷下保住了物品。"}
                ]
            },
            {
                "text": "装作只是欣赏一件普通的古董茶宠，极其自然地将其滑入袖管",
                "outcomes": [
                    {"give_item": "item_eyeless_jade_guanyin", "energy": 0, "hunger": 0, "money": 0, "msg": "完美的心理伪装掩盖了你对未知的恐惧。你毫无波澜地将这件散发着末日压迫感的物品收入囊中。"},
                    {"give_item": None, "energy": -15, "hunger": 0, "money": -35, "msg": "玉石非自然的冰冷让你的手部发生严重痉挛。物品掉落在茶台上发出一声脆响，随后的联合清道夫将其没收，你还遭到了内部怀疑。"}
                ]
            },
            {
                "text": "认为这只是富豪装神弄鬼的把戏，直接将其交给黑市古董商换取现金",
                "outcomes": [
                    {"give_item": None, "energy": 0, "hunger": 0, "money": 190, "msg": "你用纯粹的商业逻辑解构了神秘主义。这块顶级羊脂玉在地下黑市卖出了高价，你获取了丰厚的现金回流。"},
                    {"give_item": None, "energy": -10, "hunger": 0, "money": -30, "msg": "古董商在看到那两道血红沁痕后满脸惊恐地拒绝收购。你白白支付了违约金与黑市通道费，度过了毫无收益的一晚。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "识别出其摆放位置是某种用于屏蔽‘高维凝视’的风水绝阵，踩着特定的八卦方位安全取下",
            "outcomes": [
                {"give_item": "item_eyeless_jade_guanyin", "energy": 0, "hunger": 0, "money": 150, "msg": "对隐秘风水学的逆向运用切断了压迫感。你安全获取了玉观音，并顺带发现了茶台夹层中藏匿的离岸金库秘钥。"},
                {"give_item": "item_eyeless_jade_guanyin", "energy": -15, "hunger": 0, "money": -45, "msg": "踏错方位引发了室内残存的磁场紊乱。你的心脏监测设备被彻底烧毁，在阵发性的心悸中拿走了这枚玉坠。"}
            ]
        }
    }
],
"iq_5": [
    {
        "id": "ev_iq5_k1",
        "title": "嗜血的医疗算法",
        "desc": "公司接到了某大型医疗挂号平台的算法外包订单。主管要求你修改动态定价模型，当系统检测到用户搜索‘儿童急救’、‘重症’等关键词，且定位在凌晨时，将挂号服务费上调三百个百分点。",
        "options": [
            {
                "text": "在底层逻辑中植入过滤正则，使该加价机制对核心急救词汇失效",
                "outcomes": [
                    {"give_wound": None, "karma": 6, "energy": -8, "hunger": 0, "money": -30, "msg": "你通过代码阻断了资本的嗜血。急救患者免遭剥削，但系统转化率未达标，你被扣除了本周的代码贡献奖金。"},
                    {"give_wound": None, "karma": 6, "energy": -15, "hunger": 0, "money": -70, "msg": "代码审查工具发现了你的过滤正则。你面临了合规警告，并被迫承担了部分未能实现的预期利润损失。"}
                ]
            },
            {
                "text": "编写一段冗余的弹窗确认代码，以系统延迟为由暂缓该加价机制的上线",
                "outcomes": [
                    {"give_wound": None, "karma": 6, "energy": 0, "hunger": 0, "money": 0, "msg": "技术故障是最好的借口。加价机制被推迟，你维持了日常的代码产出。"},
                    {"give_wound": None, "karma": -8, "energy": 0, "hunger": 0, "money": 35, "msg": "主管直接绕过你将旧版的高价模块强制上线。你未能改变任何事，并收取了模块部署的常规维护费。"}
                ]
            },
            {
                "text": "运用最高效的机器学习库，将用户的绝望程度完美转化为动态溢价曲线",
                "outcomes": [
                    {"give_wound": None, "karma": -15, "energy": 0, "hunger": 0, "money": 180, "msg": "你用最精密的数学榨干了患者的生存资金。平台利润暴涨，你获取了极高的算法抽成。"},
                    {"give_wound": None, "karma": -15, "energy": 0, "hunger": 0, "money": 45, "msg": "过高的溢价触发了物价局的自动监控。平台被迫下线了该功能，你仅拿到基础的开发工资。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "反向骇入竞争对手的API，将这种极度败坏道德的定价逻辑强制注入对方的服务器",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 120, "msg": "你利用算法摧毁了对手的声誉。竞争平台陷入舆论风暴，你避免了作恶并获取了公司下发的商战奖金。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 160, "msg": "注入操作被对方的防火墙拦截。你以此为由向公司申请了额外的技术攻坚预算，将其私吞后放弃了操作。"}
            ]
        }
    },
    {
        "id": "ev_iq5_k2",
        "title": "诱捕蓝领的网",
        "desc": "你正在优化一款针对底层蓝领的现金贷APP。新需求要求你增加‘多头借贷隐藏’功能，故意掩盖其在其他平台的债务数据，诱导其签署足以导致家破人亡的极高杠杆协议。",
        "options": [
            {
                "text": "修改前端渲染逻辑，在协议签署前强制弹出长达十秒的红色风险警告",
                "outcomes": [
                    {"give_wound": None, "karma": 6, "energy": -5, "hunger": 0, "money": -25, "msg": "红色警告大幅降低了借贷转化率。你保住了一部分人的底线，承担了转化率下降带来的薪资惩罚。"},
                    {"give_wound": None, "karma": 6, "energy": -20, "hunger": 0, "money": -85, "msg": "产品经理发现了你的前端篡改。你被强制要求通宵重写代码，扣除了当月绩效并耗尽了体力。"}
                ]
            },
            {
                "text": "故意制造接口的偶发性超时，使得高风险用户的借贷请求在底层被随机拒绝",
                "outcomes": [
                    {"give_wound": None, "karma": 6, "energy": 0, "hunger": 0, "money": 0, "msg": "网络波动掩盖了你的干预。部分高风险借贷被物理阻断，你未留下违规痕迹。"},
                    {"give_wound": None, "karma": -8, "energy": 0, "hunger": 0, "money": 40, "msg": "运维部门迅速修复了接口超时。借贷网络恢复畅通，你按时领取了接口调试的津贴。"}
                ]
            },
            {
                "text": "全面落实多头借贷的掩盖逻辑，并加入动态催收名单自动生成的模块",
                "outcomes": [
                    {"give_wound": None, "karma": -15, "energy": 0, "hunger": 0, "money": 190, "msg": "你编织了一张毫无破绽的债务绞肉网。放贷规模呈指数级上升，你获得了高昂的架构师分红。"},
                    {"give_wound": None, "karma": -15, "energy": 0, "hunger": 0, "money": 50, "msg": "大量死账导致资方资金链出现短暂波动。你的分红被延期发放，仅拿到了少量的开发费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "识别出资方用于规避监管的隐秘账户，将其暴露给反洗钱追踪系统的爬虫",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 130, "msg": "监管的铁拳粉碎了资方的资金池。现金贷APP被迫关停，你通过做空资方关联公司获取了丰厚回报。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 180, "msg": "资方高层动用关系压下了追踪。你借机向资方出售了系统漏洞的修补方案，获取了巨额封口费。"}
            ]
        }
    },
    {
        "id": "ev_iq5_k3",
        "title": "成瘾的深渊",
        "desc": "一款面向留守儿童的短视频应用要求你升级算法。你需要利用多巴胺奖赏机制的心理学模型，将‘低俗暴力’与‘虚假炫富’内容精准投喂，以榨取他们每天超过十小时的屏幕时间。",
        "options": [
            {
                "text": "在连续观看两小时后，通过底层强制降低视频缓存速度以引发卡顿",
                "outcomes": [
                    {"give_wound": None, "karma": 6, "energy": -10, "hunger": 0, "money": -35, "msg": "人为的物理卡顿切断了多巴胺循环。日活数据出现了小幅下滑，你承受了数据未达标的奖金扣除。"},
                    {"give_wound": None, "karma": 6, "energy": -25, "hunger": 0, "money": -90, "msg": "卡顿问题被定性为严重的生产事故。你被降级处理，并承担了事故定损的罚金，身心俱疲。"}
                ]
            },
            {
                "text": "将科普类与自然类视频的权重在深夜时段悄悄上调，试图稀释成瘾内容",
                "outcomes": [
                    {"give_wound": None, "karma": 6, "energy": 0, "hunger": 0, "money": 0, "msg": "隐蔽的权重调整缓解了部分精神毒害。你维持了表面数据的平稳，没有引起算法审核组的注意。"},
                    {"give_wound": None, "karma": -8, "energy": 0, "hunger": 0, "money": 45, "msg": "商业引擎自动纠正了未产生商业价值的科普权重。毒害继续蔓延，你获得了算法自适应的优化补贴。"}
                ]
            },
            {
                "text": "彻底放开道德限制，将算法打造为最精密的精神毒品分发机器",
                "outcomes": [
                    {"give_wound": None, "karma": -15, "energy": 0, "hunger": 0, "money": 210, "msg": "用户留存率突破了历史极值。数以千万计的儿童沉沦于信息垃圾，你踩着他们的时间换取了顶格的分红。"},
                    {"give_wound": None, "karma": -15, "energy": 0, "hunger": 0, "money": 55, "msg": "极端的算法导致服务器宽带成本超标。公司缩减了项目的利润分配，你仅拿到基本提成。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "捕捉到该应用高管子女的设备MAC地址，将成瘾算法对其进行十倍强度的定向轰炸",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 140, "msg": "高管在察觉子女异样后恐慌地要求下调了整体算法强度。你以系统维护的名义截留了项目资金。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 170, "msg": "高管直接物理没收了子女的设备并未下调全局算法。你以知晓内情为由索取了封口费，任由算法继续运行。"}
            ]
        }
    },
    {
        "id": "ev_iq5_k4",
        "title": "敲诈的数据库",
        "desc": "你的数据挖掘脚本无意中汇聚了一批高净值用户的极端隐私（重疾、婚外情、非法交易）。上级指示你将这些数据结构化打包，以供黑市上的定向敲诈广告商购买。",
        "options": [
            {
                "text": "编写深度覆写程序，将这批隐私数据从物理扇区上彻底粉碎",
                "outcomes": [
                    {"give_wound": None, "karma": 6, "energy": -12, "hunger": 0, "money": -40, "msg": "你切断了罪恶的源头。数据的流失让公司愤怒，你被迫承担了数据恢复失败的巨额扣款。"},
                    {"give_wound": None, "karma": 6, "energy": -30, "hunger": 0, "money": -100, "msg": "覆写过程触发了防泄漏警报。你在高压盘问下坚称是操作失误，缴纳了高额罚金，精神极度内耗。"}
                ]
            },
            {
                "text": "对核心字段进行高强度的非对称加密，声称密钥在生成过程中损毁",
                "outcomes": [
                    {"give_wound": None, "karma": 6, "energy": 0, "hunger": 0, "money": 0, "msg": "加密操作让数据变为无效的乱码。你拖延了交货，在技术的伪装下保全了这些人的生活。"},
                    {"give_wound": None, "karma": -8, "energy": 0, "hunger": 0, "money": 50, "msg": "上级调动了算力破解了加密。数据如期交付黑市，你获取了数据整理的保底加工费。"}
                ]
            },
            {
                "text": "毫无心理负担地完成清洗与分类，生成最完美的勒索目标画像索引",
                "outcomes": [
                    {"give_wound": None, "karma": -15, "energy": 0, "hunger": 0, "money": 220, "msg": "你为勒索者提供了最精准的导航。黑市买家给出了天价，你从这笔肮脏的交易中抽走了丰厚的提成。"},
                    {"give_wound": None, "karma": -15, "energy": 0, "hunger": 0, "money": 60, "msg": "买家认为部分数据时效性不足进行了压价。你仅拿到了较低比例的抽成，罪恶依然蔓延。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "在数据库中检索出上级领导的黑料，将其单独打包发送至该领导的工作邮箱",
            "outcomes": [
                {"give_wound": None, "karma": 12, "energy": 0, "hunger": 0, "money": 150, "msg": "精准的反向威慑迫使上级叫停了该项目。你不仅保护了数据库，还从上级手中勒索到了一笔巨款。"},
                {"give_wound": None, "karma": 0, "energy": 0, "hunger": 0, "money": 190, "msg": "上级动用资金抹平了自己的黑料。你收下了他为了息事宁人下发的巨额封口费，并交出了剩余的数据包。"}
            ]
        }
    },
    {
        "id": "ev_iq5_w1",
        "title": "黑盒审查",
        "desc": "为了掩盖公司对用户通讯录的非法抓取，你被锁在一间没有窗户、冷气极强的机房内。你必须在面临监管突击检查前的七十二小时内，对数千万行底层代码进行无缝的逻辑重构。",
        "options": [
            {
                "text": "放弃整体重构，仅编写简单的正则替换脚本修改表层变量名，随后闭目养神",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 45, "msg": "你保持了理智与体力。浅层的修改勉强应付了初步的机器审查，你拿到了基础的加班费。"},
                    {"give_wound": "w_iq_visual_cortex", "energy": 0, "hunger": 0, "money": 10, "msg": "即便只是短时间的屏幕凝视，密集的代码依然引发了视觉皮层疲劳。你带着眼球后方的牵拉痛获取了少量补贴。"}
                ]
            },
            {
                "text": "死死盯住屏幕，手动逐个模块筛查并重写异常的调用接口",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 110, "msg": "高强度的脑力劳动清理了核心违规逻辑。公司顺利通过了审查，下发了高额的危机公关奖。"},
                    {"give_wound": "w_iq_visual_cortex", "energy": 0, "hunger": 0, "money": 0, "msg": "连续高频的视觉焦点切换导致了神经异常放电。你陷入了视野中心出现盲点的皮层疲劳综合征。"}
                ]
            },
            {
                "text": "吞下两片处方兴奋剂，在极致的亢奋中彻底打碎并重建整个数据框架",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 230, "msg": "你以一己之力完成了整个团队的工作量。监管层查无所获，你获得了顶格的技术攻坚奖金。"},
                    {"give_wound": "w_iq_visual_cortex", "energy": 0, "hunger": 0, "money": -35, "msg": "药物反噬与视觉过载同时降临。持续的强光刺激引发了严重的颅神经锐痛，你支付了急救诊疗费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "发现监管部门的审查探针留有一个后门协议，直接注入休眠代码让其返回通过信号",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 160, "msg": "技术碾压规避了肉体的损耗。探针被完美欺骗，你获得了全部的攻坚奖金并保留了精力。"},
                {"give_wound": "w_iq_visual_cortex", "energy": 0, "hunger": 0, "money": 20, "msg": "注入休眠代码时触发了屏幕的防频闪干扰。高频蓝光直击视网膜，你在视觉皮层过载中勉强领取了奖金。"}
            ]
        }
    },
    {
        "id": "ev_iq5_w2",
        "title": "深渊的逻辑",
        "desc": "在测试一种新的深度学习行为预测模型时，算法突然表现出一种令人毛骨悚然的效率，它似乎比人类更懂得如何精确量化并榨取绝望。在调试这些反人类的神经网络权重时，你感觉自己正在注视着某个无底的黑洞。",
        "options": [
            {
                "text": "切断服务器的网络连接，执行安全回滚程序退回上一个稳定版本",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 50, "msg": "你及时阻断了这种不可控的异化。模型退回了平庸的版本，你获取了基础的测试报酬。"},
                    {"give_wound": "w_intuition_cognitive_dissociation", "energy": 0, "hunger": 0, "money": 15, "msg": "即使及时回滚，那几秒钟展现出的纯粹恶意的逻辑代码依然对你造成了精神冲击。你陷入了轻度的认知解离。"}
                ]
            },
            {
                "text": "手动追踪那些导致效率暴增的异常神经元权重分布",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 120, "msg": "你解析了这种反人类的高效规律。模型被成功部署，公司下发了高额的算法突破奖金。"},
                    {"give_wound": "w_intuition_cognitive_dissociation", "energy": 0, "hunger": 0, "money": 0, "msg": "深度解析罪恶的代价是同化。海量的负面情感变量摧毁了你的信息筛选机制，导致了严重的现实抽离感。"}
                ]
            },
            {
                "text": "直接将自己的脑机测试端口与算法主干同步，以最高的直觉去感受它的演化边界",
                "outcomes": [
                    {"give_wound": None, "energy": 0, "hunger": 0, "money": 250, "msg": "你化身为这台冰冷机器的先知。完美的商业收割模型诞生，你获取了极其惊人的研发分红。"},
                    {"give_wound": "w_intuition_cognitive_dissociation", "energy": 0, "hunger": 0, "money": -45, "msg": "算法反馈的深渊信息流瞬间击穿了前额叶皮层。你在彻底的认知解离中解除了连接，并承担了心理创伤的治疗费。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "意识到算法在模仿公司CEO的精神病态特征，向核心层注入一段镜像悖论代码",
            "outcomes": [
                {"give_wound": None, "karma": 4, "energy": 0, "hunger": 0, "money": 170, "msg": "镜像悖论让算法陷入了自我否定的死循环。你化解了危机，并以排查未知bug为由获取了专项津贴。"},
                {"give_wound": "w_intuition_cognitive_dissociation", "energy": 0, "hunger": 0, "money": 25, "msg": "悖论代码在生效前产生了剧烈的逻辑反噬。你在对抗中承受了认知断层的痛苦，仅获取了少量补助。"}
            ]
        }
    },
    {
        "id": "ev_tech5_i1",
        "title": "前任的工位",
        "desc": "上一任算法架构师因为重度精神衰弱在工位上猝死了，行政部门要求你接手并清空他的办公桌。在堆满抗抑郁药和满是焦虑抓痕的抽屉深处，你发现了一尊黄铜貔貅摆件。它的双眼被红铜丝死死缝合，垫在它下面的一张废纸上用带血的笔迹写着：‘闭着眼睛收割吧，它在替天上的东西吃我们’。",
        "options": [
            {
                "text": "用他的旧西装将其严密包裹，避开楼道的监控塞进自己的双肩包里",
                "outcomes": [
                    {"give_item": "item_blind_pixiu", "energy": -10, "hunger": 0, "money": -20, "msg": "那股压抑的气息让你在搬运时呼吸困难。你因处理遗物过慢被扣除了部分工时，但成功将这尊邪性的摆件带出。"},
                    {"give_item": "item_blind_pixiu", "energy": -25, "hunger": 0, "money": -60, "msg": "沉重的黄铜在背包里发出了闷响。安保人员对你进行了盘查，你缴纳了‘私拿公司财物’的罚款才将事情压下。"}
                ]
            },
            {
                "text": "假装这是毫无价值的风水垃圾，随手将其扫进保洁阿姨的推车底层",
                "outcomes": [
                    {"give_item": "item_blind_pixiu", "energy": 0, "hunger": 0, "money": 0, "msg": "完美的心理伪装掩盖了你对未知的恐惧。下班后你在垃圾站毫无代价地找回了这件物品。"},
                    {"give_item": None, "energy": -15, "hunger": 0, "money": -35, "msg": "保洁阿姨嫌弃它造型诡异，直接将其扔进了工业粉碎机。你一无所获，并在翻找垃圾时沾染了恶臭。"}
                ]
            },
            {
                "text": "无视那些疯癫的呓语，用螺丝刀把貔貅嘴里的暗红色结晶全部撬下来变现",
                "outcomes": [
                    {"give_item": None, "energy": 0, "hunger": 0, "money": 190, "msg": "你用纯粹的资本唯物主义解构了恐惧。暗红结晶在地下市场卖出了高价，黄铜躯壳被你丢弃。"},
                    {"give_item": None, "energy": -10, "hunger": 0, "money": -30, "msg": "结晶碎裂的瞬间散发出一股极其刺鼻的致幻气体。你产生了强烈的偏头痛，支付了医疗费，放弃了撬取。"}
                ]
            }
        ],
        "hidden_option": {
            "text": "识别出这种摆放方位是某种‘献祭’风水局，将其逆向旋转半圈切断磁场后拿起",
            "outcomes": [
                {"give_item": "item_blind_pixiu", "energy": 0, "hunger": 0, "money": 120, "msg": "你用隐秘的知识化解了物理压迫。不仅安全获取了貔貅，还发现了压在底座下的一张无记名消费卡。"},
                {"give_item": "item_blind_pixiu", "energy": -15, "hunger": 0, "money": -45, "msg": "逆向旋转触发了底座残留的静电防盗。你的指尖被严重击伤，忍着强烈的刺痛拿走了这尊摆件。"}
            ]
        }
    }
]



}