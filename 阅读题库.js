/* 阅读精练题库：选词填空 + 段落匹配。每套含 cloze（26-35）与 match（36-45） */
var READ_BANK =  [
  {
   "id": "2023-12-1",
   "ym": "2023年12月",
   "set": "第1套",
   "theme": "锻炼延寿 · 气候变化与食物",
   "cloze": {
    "title": "选词填空 · Exercising for just 10 minutes a week",
    "source": "The British Journal of Sports Medicine 最新研究",
    "bank": [
     [
      "A",
      "adjust",
      "v.",
      "调整；适应"
     ],
     [
      "B",
      "alter",
      "v.",
      "改变；改动"
     ],
     [
      "C",
      "approximately",
      "adv.",
      "大约；近似地"
     ],
     [
      "D",
      "controversial",
      "adj.",
      "有争议的"
     ],
     [
      "E",
      "coordinates",
      "v.",
      "协调；n. 坐标"
     ],
     [
      "F",
      "impact",
      "n./v.",
      "影响；作用"
     ],
     [
      "G",
      "limitations",
      "n.",
      "局限；限制（复数）"
     ],
     [
      "H",
      "moderate",
      "adj.",
      "适度的；适中的"
     ],
     [
      "I",
      "participated",
      "v.",
      "参与；参加（过去式）"
     ],
     [
      "J",
      "patterns",
      "n.",
      "模式；规律（复数）"
     ],
     [
      "K",
      "populated",
      "v.",
      "聚居；居住于（过去式）"
     ],
     [
      "L",
      "risk",
      "n.",
      "风险；危险"
     ],
     [
      "M",
      "seemingly",
      "adv.",
      "似乎；看似"
     ],
     [
      "N",
      "type",
      "n.",
      "类型；种类"
     ],
     [
      "O",
      "upper",
      "adj.",
      "上面的；上层的"
     ]
    ],
    "paras": [
     [
      "Exercising for just 10 minutes a week is linked to a longer life, according to a new study published in The British Journal of Sports Medicine."
     ],
     [
      "Several recent studies have found that even low-intensity exercise, done for a short amount of time, can have a meaningful ",
      26,
      " on health. Still, the idea that exercising for just 10 minutes a week may be enough to increase your lifespan is novel. It's also somewhat ",
      27,
      ", since the federal physical activity guidelines recommend getting at least 75 minutes of vigorous exercise or 150 minutes of ",
      28,
      " exercise each week."
     ],
     [
      "The study was based on data from more than 88,000 U.S. adults who ",
      29,
      " in the National Health Interview Survey between 1997 and 2008."
     ],
     [
      "Contrary to some research that has found an ",
      30,
      " limit to the amount of exercise that is healthy, the researchers found that there was ",
      31,
      " no limit to the longevity benefits of exercise. Even the small group of people who got 10 times the amount of exercise recommended by the federal government had a 46% lower ",
      32,
      " of death than the least active group."
     ],
     [
      "Still, observational studies like this one cannot prove cause and effect; they can only find ",
      33,
      ". The researchers also were not able to ",
      34,
      " for certain lifestyle factors that could affect lifespan, including dietary habits and changes in physical activity over time. Despite these ",
      35,
      ", the study's results are yet another indication of the power of physical activity, even in small amounts."
     ]
    ],
    "items": [
     {
      "n": 26,
      "key": "F",
      "word": "impact",
      "pos": "n./v.",
      "cn": "影响；作用",
      "slot": "a meaningful ___ + 介词 on → 填名词",
      "method": "固定搭配 have an impact on（对……有影响）。空格前有冠词、后有介词 on，锁定名词；只有 impact 能与 on 搭配表“影响”。",
      "evidence": "Several recent studies ... can have a meaningful ___ on health.",
      "words": [
       [
        "impact",
        "影响"
       ],
       [
        "low-intensity",
        "低强度的"
       ],
       [
        "lifespan",
        "寿命"
       ]
      ]
     },
     {
      "n": 27,
      "key": "D",
      "word": "controversial",
      "pos": "adj.",
      "cn": "有争议的",
      "slot": "It's also somewhat ___ → 形容词作表语",
      "method": "与前文 novel（新颖的）构成转折：指南建议每周至少 75 分钟剧烈运动，“每周只练 10 分钟就够”的说法因而有争议。",
      "evidence": "Still, the idea ... is novel. It's also somewhat ___, since the federal guidelines recommend...",
      "words": [
       [
        "controversial",
        "有争议的"
       ],
       [
        "novel",
        "新颖的"
       ],
       [
        "guideline",
        "指南"
       ]
      ]
     },
     {
      "n": 28,
      "key": "H",
      "word": "moderate",
      "pos": "adj.",
      "cn": "适度的；适中的",
      "slot": "150 minutes of ___ exercise → 形容词修饰 exercise",
      "method": "与前面的 vigorous exercise（剧烈运动）并列对照，moderate exercise 即“适度运动”，是常见并列搭配。",
      "evidence": "... at least 75 minutes of vigorous exercise or 150 minutes of ___ exercise each week.",
      "words": [
       [
        "moderate",
        "适度的"
       ],
       [
        "vigorous",
        "剧烈的"
       ],
       [
        "physical activity",
        "体育活动"
       ]
      ]
     },
     {
      "n": 29,
      "key": "I",
      "word": "participated",
      "pos": "v.",
      "cn": "参与；参加",
      "slot": "who ___ in the ... Survey → 定语从句谓语，过去式",
      "method": "participated in = 参加（调查）。主句为过去时，从句用过去式；主语 who 指代 adults，选不及物动词过去式。",
      "evidence": "The study was based on data from more than 88,000 U.S. adults who ___ in the National Health Interview Survey...",
      "words": [
       [
        "participate",
        "参与"
       ],
       [
        "survey",
        "调查"
       ],
       [
        "adult",
        "成年人"
       ]
      ]
     },
     {
      "n": 30,
      "key": "O",
      "word": "upper",
      "pos": "adj.",
      "cn": "上面的；上层的",
      "slot": "an ___ limit → 形容词修饰 limit",
      "method": "upper limit 意为“上限”，与后文 no limit（没有上限）反义对照；contrary to 提示前后语义相反。",
      "evidence": "Contrary to some research that has found an ___ limit to the amount of exercise that is healthy...",
      "words": [
       [
        "upper",
        "上层的"
       ],
       [
        "limit",
        "限制"
       ],
       [
        "contrary",
        "相反的"
       ]
      ]
     },
     {
      "n": 31,
      "key": "M",
      "word": "seemingly",
      "pos": "adv.",
      "cn": "似乎；看似",
      "slot": "there was ___ no limit → 副词修饰整句",
      "method": "句子主干完整，缺副词修饰 no limit；seemingly 表“看似、似乎”，符合研究结论的委婉语气。",
      "evidence": "... the researchers found that there was ___ no limit to the longevity benefits of exercise.",
      "words": [
       [
        "seemingly",
        "似乎"
       ],
       [
        "longevity",
        "长寿"
       ],
       [
        "benefit",
        "益处"
       ]
      ]
     },
     {
      "n": 32,
      "key": "L",
      "word": "risk",
      "pos": "n.",
      "cn": "风险；危险",
      "slot": "a 46% lower ___ of death → 名词",
      "method": "risk of death 即“死亡风险”；lower risk 更低风险，与数据 46% 对应。",
      "evidence": "... had a 46% lower ___ of death than the least active group.",
      "words": [
       [
        "risk",
        "风险"
       ],
       [
        "death",
        "死亡"
       ],
       [
        "active",
        "活跃的"
       ]
      ]
     },
     {
      "n": 33,
      "key": "J",
      "word": "patterns",
      "pos": "n.",
      "cn": "模式；规律",
      "slot": "they can only find ___ → 名词作宾语",
      "method": "观察性研究不能证明因果，只能发现 patterns（模式/规律）；空格在及物动词 find 后，需名词复数。",
      "evidence": "Still, observational studies like this one cannot prove cause and effect; they can only find ___.",
      "words": [
       [
        "pattern",
        "模式"
       ],
       [
        "observational",
        "观察性的"
       ],
       [
        "cause and effect",
        "因果关系"
       ]
      ]
     },
     {
      "n": 34,
      "key": "A",
      "word": "adjust",
      "pos": "v.",
      "cn": "调整；校正",
      "slot": "were not able to ___ for → 动词原形",
      "method": "adjust for 是固定搭配，表“（统计上）校正、调整混杂因素”；to 后接动词原形。",
      "evidence": "The researchers also were not able to ___ for certain lifestyle factors that could affect lifespan...",
      "words": [
       [
        "adjust",
        "调整"
       ],
       [
        "lifestyle",
        "生活方式"
       ],
       [
        "factor",
        "因素"
       ]
      ]
     },
     {
      "n": 35,
      "key": "G",
      "word": "limitations",
      "pos": "n.",
      "cn": "局限；限制",
      "slot": "Despite these ___ → 名词复数",
      "method": "these 后接复数名词；limitations 承接上文“未能校正生活方式因素”，指研究的局限。",
      "evidence": "Despite these ___, the study's results are yet another indication of the power of physical activity...",
      "words": [
       [
        "limitation",
        "局限"
       ],
       [
        "indication",
        "表明"
       ],
       [
        "amount",
        "数量"
       ]
      ]
     }
    ]
   },
   "match": {
    "title": "段落匹配 · How Climate Change Will Affect What You Eat",
    "source": "BBC Future / Columbia University / Andrew Jarvis 等",
    "paras": [
     [
      "A",
      "Earlier this year, scientists warned that one in six animal species could go extinct due to climate change. Could the same thing happen to our crops and other foodstuffs too?"
     ],
     [
      "B",
      "It's clear that farmers in many parts of the world are going to find things harder in the coming decades. Last week, BBC Future explored one scientist's efforts to help crops cope with the increased probability of droughts. By using the genes from resurrection plants, Jill Farrant of the University of Cape Town is exploring whether she can design crops to survive for much longer periods without water."
     ],
     [
      "C",
      "But if we can't find ways to protect other foods, will they survive climate change? Fortunately, there is some good news on this front. Despite alarmist headlines about “foods that are going extinct,” there is no evidence that major food types like beans, chocolate, wine, corn or wheat will cease to exist."
     ],
     [
      "D",
      "But that doesn't mean it's all good news for future food. We will probably have to change where we grow certain crops, as some regions get too hot. The disadvantage, obviously, is that local farmers will suffer under this situation. And some people may struggle to get the same access to certain foods. “Even if overall food production may be unaffected, food security can still be impacted,” says Margaret Walsh, a scientist at the US Department of Agriculture's Climate Change Program Office. In other words, even if a certain food is still grown on some corner of the Earth, it doesn't mean that everyone will continue to have the same degree of access as today."
     ],
     [
      "E",
      "Overall, the yields of many foods, from staples to life-enhancing extras such as coffee and chocolate, will likely be impacted by climate change too. How those decreases will be felt will depend on the degree of warming and the crop in question, but in general, “anything over about 30°C is very bad for crops,” says Wolfram Schlenker, an associate professor of international and public affairs at Columbia University."
     ],
     [
      "F",
      "In the US—the world's largest producer of corn and soybeans—farms can move north to some degree, Schlenker says. But eventually, yields will likely suffer because the soil north of Iowa declines in quality—a legacy of glacial expansion. Other studies, including studies of wheat in India and corn in Africa, also found that there is a threshold above which yields sharply decline: crops can adapt and move, but only to a point. “What's common to all studies is the finding that extreme heat is damaging to crop growth, although exact cutoffs vary by crop,” Schlenker says. “If predictions for the end of the century are true, though, I think a lot of agricultural areas in the US will see significant hits.”"
     ],
     [
      "G",
      "Under current conditions, about 4% of the world's croplands experience drought in any given year, but by the end of the century those conditions are forecast to jump to about 18% per year. Some studies indicate that horticulture crops—generally, everything besides staples—may be impacted most severely, largely because they tend to be confined to a smaller geographic area. Researcher Andrew Jarvis and his colleagues found that 80% of coffee-growing zones in Central America and Brazil could become unsuitable by 2050, for example, while climate change will likely have “great impacts” on cocoa production in West Africa. “High quality chocolate will be less available in the future, and if you want it, you'll have to pay a lot more for it,” Jarvis says."
     ],
     [
      "H",
      "This means that, for those who can afford it, some foods will simply cost them more in the future. But for poorer people, those same price jumps will likely cause certain foods to go extinct from their diets. “The more you reduce, the shorter the supply, and the higher the price will jump,” Schlenker says."
     ],
     [
      "I",
      "Another potential climate change-induced problem is our dependence on commodity crops—wheat, soybeans, corn and rice—which currently provide humanity with 75% of its calories, either directly or indirectly through the animals we raise on those crops. Jarvis and his colleagues also found that, over the past five decades, the world has seen an increasing standardisation of diets; the foods we eat globally today are 36% more similar than they were in 1961. While this can be good news for the world's poorest people who now consume more calories, protein and fat than in the past, homogeneity and over-dependence on a handful of staples leaves us vulnerable to threats such as drought, disease and pests—all of which are predicted to worsen in many parts of the world as a result of climate change."
     ],
     [
      "J",
      "There are ways we could soften the coming blow to the global food supply, however. Like Farrant's work with resurrection crops, a number of companies, organisations and researchers are aiming to create drought- and temperature-resistant crops through genetic engineering and conventional breeding. For now, the jury is still out as to how successful those endeavours will be. “The people at Monsanto who I've talked to are much more optimistic that they'll be able to engineer heat-tolerant crops,” Schlenker says. “On the other hand, scientists at the USDA who I've spoken with are much more cautious.”"
     ],
     [
      "K",
      "Until genetic engineering comes to fruition, other strategies might also help in some places, including applying more fertiliser, implementing better irrigation, using machinery that gets crops out of the field faster or installing storage facilities to delay spoilage. “Many places could benefit a great deal just by using technologies that already exist,” Walsh says. “General farm management can go a long way toward easing changes.”"
     ],
     [
      "L",
      "Finally, diversifying our diet away from heat-sensitive wheat, corn, rice and other crops could also help. “We've seen profound changes in the last decades in what we eat largely as a result of international trade, and I think that trend toward more diversification will continue,” Jarvis says. “Depending on a greater number of plant species creates a more vigorous and less risky food system—and one that provides a broader range of nutritional requirements.”"
     ]
    ],
    "items": [
     {
      "n": 36,
      "key": "D",
      "stmt": "One consequence of climate change is that some people may not have adequate access to certain foods.",
      "evidence": "D 段：And some people may struggle to get the same access to certain foods.（即使总产量不受影响，粮食安全仍可能受损。）",
      "method": "题干 adequate access 对应原文 get the same access；food security 是对该句的同义复述。",
      "words": [
       [
        "consequence",
        "后果"
       ],
       [
        "adequate",
        "足够的"
       ],
       [
        "access",
        "获取途径"
       ],
       [
        "food security",
        "粮食安全"
       ]
      ]
     },
     {
      "n": 37,
      "key": "I",
      "stmt": "People around the world are eating foods more similar than what they used to eat.",
      "evidence": "I 段：the foods we eat globally today are 36% more similar than they were in 1961.",
      "method": "more similar 原词复现；used to eat 对应 than they were in 1961，定位全球饮食标准化。",
      "words": [
       [
        "similar",
        "相似的"
       ],
       [
        "diet",
        "饮食"
       ],
       [
        "standardisation",
        "标准化"
       ]
      ]
     },
     {
      "n": 38,
      "key": "B",
      "stmt": "A recent news report talked about scientific efforts to help crops survive droughts through genetic engineering.",
      "evidence": "B 段：Last week, BBC Future explored one scientist's efforts to help crops cope with droughts. By using the genes from resurrection plants...",
      "method": "BBC Future = news report；efforts、cope with droughts 与题干 survive droughts 对应；genes 对应 genetic engineering。",
      "words": [
       [
        "drought",
        "干旱"
       ],
       [
        "genetic engineering",
        "基因工程"
       ],
       [
        "resurrection",
        "复活"
       ]
      ]
     },
     {
      "n": 39,
      "key": "G",
      "stmt": "It is predicted that climate change will affect the availability and price of quality chocolate.",
      "evidence": "G 段：High quality chocolate will be less available in the future, and if you want it, you'll have to pay a lot more for it.",
      "method": "less available = availability 受影响；pay a lot more = price 上涨；quality chocolate 原词定位。",
      "words": [
       [
        "availability",
        "可获得性"
       ],
       [
        "cocoa",
        "可可"
       ],
       [
        "severe",
        "严重的"
       ]
      ]
     },
     {
      "n": 40,
      "key": "A",
      "stmt": "People wonder if certain crops and foodstuffs could disappear like some animal species due to climate change.",
      "evidence": "A 段：one in six animal species could go extinct due to climate change. Could the same thing happen to our crops and other foodstuffs too?",
      "method": "设问句对应题干 wonder；animal species、crops and foodstuffs、go extinct 全部原词复现。",
      "words": [
       [
        "crop",
        "农作物"
       ],
       [
        "foodstuff",
        "食物"
       ],
       [
        "extinct",
        "灭绝的"
       ]
      ]
     },
     {
      "n": 41,
      "key": "F",
      "stmt": "Although farms in the US can move a bit northward, crop yields may decrease.",
      "evidence": "F 段：In the US ... farms can move north to some degree. But eventually, yields will likely suffer...",
      "method": "move north to some degree = move a bit northward；yields will suffer = yields may decrease，转折 But 对应 Although。",
      "words": [
       [
        "yield",
        "产量"
       ],
       [
        "northward",
        "向北"
       ],
       [
        "decline",
        "下降"
       ]
      ]
     },
     {
      "n": 42,
      "key": "L",
      "stmt": "One possible solution to the food security problem is diversification of diet.",
      "evidence": "L 段：Finally, diversifying our diet away from heat-sensitive wheat, corn, rice and other crops could also help.",
      "method": "diversifying our diet = diversification of diet；could also help = possible solution。",
      "words": [
       [
        "solution",
        "解决办法"
       ],
       [
        "diversification",
        "多样化"
       ],
       [
        "nutritional",
        "营养的"
       ]
      ]
     },
     {
      "n": 43,
      "key": "J",
      "stmt": "It remains unsettled whether the global food supply problem can be solved by creating heat-tolerant crops through genetic engineering.",
      "evidence": "J 段：For now, the jury is still out as to how successful those endeavours will be.（基因工程培育耐热作物）",
      "method": "the jury is still out = remains unsettled；endeavours 指 create drought- and temperature-resistant crops through genetic engineering。",
      "words": [
       [
        "unsettled",
        "未定的"
       ],
       [
        "heat-tolerant",
        "耐热的"
       ],
       [
        "endeavour",
        "努力"
       ],
       [
        "optimistic",
        "乐观的"
       ]
      ]
     },
     {
      "n": 44,
      "key": "H",
      "stmt": "Poor people may have to give up eating certain foods because of their high prices.",
      "evidence": "H 段：But for poorer people, those same price jumps will likely cause certain foods to go extinct from their diets.",
      "method": "poorer people = poor people；go extinct from their diets = give up eating；price jumps = high prices。",
      "words": [
       [
        "give up",
        "放弃"
       ],
       [
        "price jump",
        "价格上涨"
       ],
       [
        "diet",
        "饮食"
       ]
      ]
     },
     {
      "n": 45,
      "key": "K",
      "stmt": "A number of existing farming technologies could be used to reduce the negative effect of climate change on food production.",
      "evidence": "K 段：Many places could benefit a great deal just by using technologies that already exist. General farm management can go a long way toward easing changes.",
      "method": "technologies that already exist = existing farming technologies；easing changes = reduce the negative effect。",
      "words": [
       [
        "existing",
        "现有的"
       ],
       [
        "irrigation",
        "灌溉"
       ],
       [
        "storage",
        "储存"
       ],
       [
        "spoilage",
        "腐坏"
       ]
      ]
     }
    ]
   }
  },
  {
   "id": "2025-06-1",
   "ym": "2025年6月",
   "set": "第1套",
   "theme": "儿童声誉认知 · Design Ventura 设计竞赛",
   "cloze": {
    "title": "选词填空 · How children learn to manage their reputation",
    "source": "社会心理学研究：儿童自我呈现与声誉认知",
    "bank": [
     [
      "A",
      "accepted",
      "v.",
      "接受；接纳（过去分词）"
     ],
     [
      "B",
      "audiences",
      "n.",
      "受众；观众（复数）"
     ],
     [
      "C",
      "building",
      "v.",
      "建立；建造（动名词）"
     ],
     [
      "D",
      "complex",
      "adj.",
      "复杂的"
     ],
     [
      "E",
      "constitutes",
      "v.",
      "构成（第三人称单数）"
     ],
     [
      "F",
      "deputies",
      "n.",
      "代理人；副手（复数，干扰项）"
     ],
     [
      "G",
      "previously",
      "adv.",
      "先前；以前"
     ],
     [
      "H",
      "revolving",
      "v.",
      "旋转；围绕（动名词，干扰项）"
     ],
     [
      "I",
      "samples",
      "n.",
      "样本；样品（复数，干扰项）"
     ],
     [
      "J",
      "selected",
      "v.",
      "挑选；选择（过去式，干扰项）"
     ],
     [
      "K",
      "solemn",
      "adj.",
      "严肃的；庄严的（干扰项）"
     ],
     [
      "L",
      "struggle",
      "v./n.",
      "挣扎；奋斗"
     ],
     [
      "M",
      "suddenly",
      "adv.",
      "突然"
     ],
     [
      "N",
      "understand",
      "v.",
      "理解；明白"
     ],
     [
      "O",
      "vary",
      "v.",
      "改变；使多样化"
     ]
    ],
    "paras": [
     [
      "Psychologists have long been interested in how we construct our identities and the sorts of strategies that we use to present ourselves in society. New findings suggest that the kinds of ",
      26,
      " and strategic self-presentation behaviour we see in adults appear at a much younger age than ",
      27,
      " known."
     ],
     [
      "Research shows that a child's awareness of social standing comes from adults. Like grown-ups, kids want to be ",
      28,
      " by those they admire. Interactive experiences may provide opportunities for children to learn about what ",
      29,
      " a desirable reputation and the kinds of strategies that are effective for ",
      30,
      " a good reputation in their social environment."
     ],
     [
      "Five-year-olds aren't just aware of their reputations, they also behave strategically to alter their outward image. They will ",
      31,
      " their behaviour in order to appear moral or socially good in the eyes of key observers. While we know that adults use a large variety of attributes to manage and create impressions, we don't yet know whether children ",
      32,
      " and use the fact that different attributes are valuable at different times to different ",
      33,
      ". It's important for us to further consider where in this process children succeed in controlling their reputation and where they ",
      34,
      "."
     ],
     [
      "A question to think about is, “What happens even earlier than age five?” Children don't just show up to the first day of kindergarten and have the idea of reputation pop ",
      35,
      " into existence. The logical question to ask is, “What happens even earlier?”"
     ]
    ],
    "items": [
     {
      "n": 26,
      "key": "D",
      "word": "complex",
      "pos": "adj.",
      "cn": "复杂的",
      "slot": "the kinds of ___ and strategic behaviour → 形容词并列修饰 behaviour",
      "method": "空格与 strategic 并列修饰 behaviour，需形容词；complex and strategic 意为“复杂而有策略的”自我呈现行为。",
      "evidence": "New findings suggest that the kinds of ___ and strategic self-presentation behaviour we see in adults appear at a much younger age...",
      "words": [
       [
        "complex",
        "复杂的"
       ],
       [
        "strategic",
        "策略性的"
       ],
       [
        "self-presentation",
        "自我呈现"
       ]
      ]
     },
     {
      "n": 27,
      "key": "G",
      "word": "previously",
      "pos": "adv.",
      "cn": "先前；以前",
      "slot": "than ___ known → 副词修饰过去分词 known",
      "method": "than previously known 是固定比较结构，意为“比先前所知的”；修饰 known 用副词。",
      "evidence": "...appear at a much younger age than ___ known.",
      "words": [
       [
        "previously",
        "先前"
       ],
       [
        "age",
        "年龄"
       ],
       [
        "awareness",
        "意识"
       ]
      ]
     },
     {
      "n": 28,
      "key": "A",
      "word": "accepted",
      "pos": "v.",
      "cn": "接受；接纳",
      "slot": "want to be ___ by → 被动语态（过去分词）",
      "method": "be accepted by 意为“被……接纳”；be + 过去分词 + by 结构，符合“孩子希望被仰慕的人接纳”。",
      "evidence": "Like grown-ups, kids want to be ___ by those they admire.",
      "words": [
       [
        "accept",
        "接纳"
       ],
       [
        "admire",
        "仰慕"
       ],
       [
        "standing",
        "地位"
       ]
      ]
     },
     {
      "n": 29,
      "key": "E",
      "word": "constitutes",
      "pos": "v.",
      "cn": "构成",
      "slot": "what ___ a desirable reputation → 从句谓语，第三人称单数",
      "method": "what constitutes a desirable reputation 意为“什么构成了令人向往的声誉”；主语 what 视作单数，谓语用三单 constitutes。",
      "evidence": "...children to learn about what ___ a desirable reputation...",
      "words": [
       [
        "constitute",
        "构成"
       ],
       [
        "desirable",
        "令人向往的"
       ],
       [
        "reputation",
        "声誉"
       ]
      ]
     },
     {
      "n": 30,
      "key": "C",
      "word": "building",
      "pos": "v.",
      "cn": "建立；营造",
      "slot": "effective for ___ a reputation → 介词 for 后接动名词",
      "method": "for 是介词，后接动名词；building a good reputation 意为“建立良好声誉”。",
      "evidence": "...strategies that are effective for ___ a good reputation in their social environment.",
      "words": [
       [
        "build",
        "建立"
       ],
       [
        "effective",
        "有效的"
       ],
       [
        "environment",
        "环境"
       ]
      ]
     },
     {
      "n": 31,
      "key": "O",
      "word": "vary",
      "pos": "v.",
      "cn": "改变；使多样化",
      "slot": "will ___ their behaviour → 助动词后接动词原形",
      "method": "will 后接原形动词；vary their behaviour 意为“调整/变换自己的行为”，与后文 appear moral 对应。",
      "evidence": "They will ___ their behaviour in order to appear moral or socially good in the eyes of key observers.",
      "words": [
       [
        "vary",
        "改变"
       ],
       [
        "observer",
        "观察者"
       ],
       [
        "outward",
        "外在的"
       ]
      ]
     },
     {
      "n": 32,
      "key": "N",
      "word": "understand",
      "pos": "v.",
      "cn": "理解；明白",
      "slot": "whether children ___ and use → 并列谓语动词原形",
      "method": "___ and use 为并列谓语，形式一致；understand and use the fact 意为“理解并利用这一事实”。",
      "evidence": "...we don't yet know whether children ___ and use the fact that different attributes are valuable...",
      "words": [
       [
        "understand",
        "理解"
       ],
       [
        "attribute",
        "特质"
       ],
       [
        "impression",
        "印象"
       ]
      ]
     },
     {
      "n": 33,
      "key": "B",
      "word": "audiences",
      "pos": "n.",
      "cn": "受众；人群",
      "slot": "to different ___ → 形容词 different 后接名词复数",
      "method": "different audiences 意为“不同的受众/人群”；different 后接可数名词复数，与 attributes 呼应。",
      "evidence": "...different attributes are valuable at different times to different ___.",
      "words": [
       [
        "audience",
        "受众"
       ],
       [
        "valuable",
        "有价值的"
       ],
       [
        "attribute",
        "特质"
       ]
      ]
     },
     {
      "n": 34,
      "key": "L",
      "word": "struggle",
      "pos": "v./n.",
      "cn": "挣扎；费劲",
      "slot": "where they succeed ... and where they ___ → 与 succeed 对照的动词原形",
      "method": "where succeed 和 where they ___ 并列对照，选与 succeed 反义的 struggle（努力却不顺）。",
      "evidence": "...consider where in this process children succeed in controlling their reputation and where they ___.",
      "words": [
       [
        "struggle",
        "挣扎"
       ],
       [
        "succeed",
        "成功"
       ],
       [
        "process",
        "过程"
       ]
      ]
     },
     {
      "n": 35,
      "key": "M",
      "word": "suddenly",
      "pos": "adv.",
      "cn": "突然",
      "slot": "pop ___ into existence → 副词修饰动词 pop",
      "method": "pop suddenly into existence 意为“突然冒出来”；句子不缺主干成分，用副词修饰 pop。",
      "evidence": "...children don't just show up to the first day of kindergarten and have the idea of reputation pop ___ into existence.",
      "words": [
       [
        "suddenly",
        "突然"
       ],
       [
        "existence",
        "存在"
       ],
       [
        "kindergarten",
        "幼儿园"
       ]
      ]
     }
    ]
   },
   "match": {
    "title": "段落匹配 · Getting young minds into design",
    "source": "Design Ventura 设计竞赛（Design Museum / Deutsche Bank）",
    "paras": [
     [
      "A",
      "Recently, a leading design federation in the UK warned that the UK could face a creative skills shortage, after the latest figures revealed a drop of almost 10 percent in students studying Design and Technology. These figures showed that the number of pupils that sat exams in Design and Technology fell 10 percent from 204,788 to 185,279 last year."
     ],
     [
      "B",
      "Chief executive John Kampfner of the Creative Industries Federation thinks that this drop in figures has worrying implications for the skills pipeline in Britain's hugely successful arts and creative industries. He said, “We already have skills shortages in many jobs such as animation and special effects.” He added: “Engineering, which requires a similar mix of creative and technical skills, also has recruitment problems.”"
     ],
     [
      "C",
      "Many other designers and architects have expressed concern over the future supply of home-grown talent for UK firms, and industry bodies have pointed out that there has been a lack of roots-level support. However, if these designers had visited the Design Museum shop in London earlier this year their fears may have been eased. With £10 to spend, they could have bought a fascinating children's toy called “Dazzle Racer”. An automotive cylinder, it included a wind-up, elastic-band-powered mechanism, minimal parts, all 100 percent recycled, and lots of stickers. It was good fun, simple, eye-catching and very original."
     ],
     [
      "D",
      "Well, you'd expect the Design Museum to commission and make some interesting items, but this one was different. Designed by a group of six Year 9 and Year 10 boys from Finchley Catholic High School, the toy was the winning entry in the museum's 2015 Design Ventura competition, which brings the business of design to life for students aged 13 to 16 by challenging them to develop a new creative, sustainable and commercially feasible product for the Design Museum shop and attracts hundreds of entries nationwide."
     ],
     [
      "E",
      "“We did Design Ventura in my previous school,” says Liam Hourican, Finchley Catholic High School's design technology curriculum leader, “Then when I changed schools four years ago, I introduced it here because it helps to develop so many skills.”"
     ],
     [
      "F",
      "The theme for last year's competition was “Move”, and Hourican began with three groups working in lunch breaks and after school before selecting the group with the most innovative idea. Each participating school may submit just one proposal. “It's the taking part and doing the work which is important,” he says. “And I never dreamt we'd win.”"
     ],
     [
      "G",
      "Catherine Ritman Smith, head of learning at the Design Museum, is expecting around 10,000 participants aged 13 to 16 to take part this year and says that the project—funded by Deutsche Bank as part of its youth engagement programme Born To Be—is the biggest event in the museum's calendar. “We started Design Ventura with around 800 young people in 2010 and it has grown steadily since,” she says. “Teachers like it because the skills are all transferable and it helps to validate the value of design as a subject,” she explains, telling me that nearly 600 schools have taken part so far."
     ],
     [
      "H",
      "So how does the competition work? A single-word theme is announced in the summer. This year it is “Change”. Schools work with groups to produce imaginative design ideas for a product in simple materials that could sell for £10 in the Design Museum shop. Participating schools then register by November and eventually submit their design idea. Along the way there is training and support for teachers and tutoring for students from designers. An additional bonus is when the winners see their design on sale in the spring of the following year."
     ],
     [
      "I",
      "Hourican and his pupils have happy memories of spending a whole day at the museum, having been selected as one of 10 shortlisted schools to present their idea to a panel of judges, including designer Jasper Conran. Then they worked with the Kin Design Studio in Shoreditch, met designers at their school and attended a lunch with Deutsche Bank employees. The students helped to make decisions and there were plenty of discussions—they changed the product's name, for example."
     ],
     [
      "J",
      "“One of the really useful things about this competition,” says Hourican, “is that there's a commercial element because the product is going on sale for real and the boys had to learn about budgeting and marketing, as well as designing their game.” Profits go to charity. “The winning team chooses where it wants the profits to go,” says Ritman Smith. “The Finchley Catholic High School product raised about £1,000 for Great Ormond Street Hospital.” Winning entries in past years have included a make-your-own cloth kit called Dove Bunting and a threefold, wallet-sized travel game with goals at each end, called Badolting."
     ],
     [
      "K",
      "It costs the schools nothing to participate in Design Ventura; the professional designers provide their services for free. Among them are architect Asif Khan, a Design Museum trustee who has worked as designer-in-residence at the museum, helping emerging architects. He has recently been commissioned to design the new Museum of London building in Smithfield."
     ],
     [
      "L",
      "Another is television presenter and interior designer Naomi Cleaver, who is one of the competition's judges. “I'm very keen to encourage young people,” she says, observing that design brings together other subjects such as literature, art, history, geography and science. “Now that design education is limited in the curriculum, I'm all in favour of competitions such as Design Ventura, which helps to bring the standard curriculum to life,” says Cleaver. “And the judging day is terrific fun. Some of these students are very imaginative. One group presented their idea in the form of a puppet show and we see some marvelous demonstration models. I'm always impressed by the levels of confidence and the support the students get from their teachers.”"
     ],
     [
      "M",
      "Ritman Smith adds: “Design technology has become a tricky subject to make a case for, and we've heard of departments closing in some schools. We find that if pupils take part in Design Ventura in Year Nine it can be the trigger which leads them to opt for it at General Certificate of Secondary Education, so we are helping to keep alive something which is crucial to industry and entrepreneurship.”"
     ]
    ],
    "items": [
     {
      "n": 36,
      "key": "H",
      "stmt": "During the course of preparing for Design Ventura, teachers receive training and support while students get tutoring from designers.",
      "evidence": "H 段：Along the way there is training and support for teachers and tutoring for students from designers.",
      "method": "training and support for teachers 对应 teachers receive training and support；tutoring for students from designers 对应 students get tutoring from designers。",
      "words": [
       [
        "training",
        "培训"
       ],
       [
        "tutoring",
        "辅导"
       ],
       [
        "designer",
        "设计师"
       ]
      ]
     },
     {
      "n": 37,
      "key": "C",
      "stmt": "A visit to the Design Museum shop in London can reduce the designers' fears about the future supply of talents educated in Britain.",
      "evidence": "C 段：if these designers had visited the Design Museum shop in London earlier this year their fears may have been eased.",
      "method": "fears may have been eased = reduce the designers' fears；Design Museum shop in London 原词定位。",
      "words": [
       [
        "ease",
        "缓解"
       ],
       [
        "talent",
        "人才"
       ],
       [
        "supply",
        "供应"
       ]
      ]
     },
     {
      "n": 38,
      "key": "L",
      "stmt": "One of Design Ventura's judges says the competition adds vigour to the standard curriculum in schools.",
      "evidence": "L 段：...competitions such as Design Ventura, which helps to bring the standard curriculum to life.（Naomi Cleaver 是评委之一）",
      "method": "bring the standard curriculum to life = add vigour to the standard curriculum；judges 对应 One of...judges。",
      "words": [
       [
        "vigour",
        "活力"
       ],
       [
        "curriculum",
        "课程"
       ],
       [
        "judge",
        "评委"
       ]
      ]
     },
     {
      "n": 39,
      "key": "A",
      "stmt": "Enrollment in Design and Technology decreased by nearly ten percent last year in the UK.",
      "evidence": "A 段：...a drop of almost 10 percent in students studying Design and Technology...fell 10 percent...last year.",
      "method": "drop/fell almost 10 percent = decreased by nearly ten percent；students studying Design and Technology = enrollment in Design and Technology。",
      "words": [
       [
        "enrollment",
        "选课人数"
       ],
       [
        "decrease",
        "下降"
       ],
       [
        "figure",
        "数字"
       ]
      ]
     },
     {
      "n": 40,
      "key": "M",
      "stmt": "Participation of ninth graders in Design Ventura can motivate them to choose design technology as their subject.",
      "evidence": "M 段：if pupils take part in Design Ventura in Year Nine it can be the trigger which leads them to opt for it...",
      "method": "Year Nine = ninth graders；trigger which leads them to opt for it = motivate them to choose...as their subject。",
      "words": [
       [
        "trigger",
        "触发因素"
       ],
       [
        "opt for",
        "选择"
       ],
       [
        "entrepreneurship",
        "创业精神"
       ]
      ]
     },
     {
      "n": 41,
      "key": "G",
      "stmt": "Design Ventura is welcomed by teachers because it helps to prove the worth of design as a school subject.",
      "evidence": "G 段：Teachers like it...it helps to validate the value of design as a subject.",
      "method": "Teachers like it = welcomed by teachers；validate the value = prove the worth。",
      "words": [
       [
        "validate",
        "证实"
       ],
       [
        "value",
        "价值"
       ],
       [
        "transferable",
        "可迁移的"
       ]
      ]
     },
     {
      "n": 42,
      "key": "K",
      "stmt": "The schools don't have to pay anything to take part in the Design Ventura competition.",
      "evidence": "K 段：It costs the schools nothing to participate in Design Ventura; the professional designers provide their services for free.",
      "method": "costs nothing = don't have to pay；participate = take part；for free 补充印证。",
      "words": [
       [
        "participate",
        "参加"
       ],
       [
        "cost",
        "花费"
       ],
       [
        "free",
        "免费的"
       ]
      ]
     },
     {
      "n": 43,
      "key": "D",
      "stmt": "Participants in Design Ventura are challenged to create sustainable and marketable products.",
      "evidence": "D 段：...challenging them to develop a new creative, sustainable and commercially feasible product...",
      "method": "challenging them = participants are challenged；sustainable 原词；commercially feasible = marketable（可畅销的）。",
      "words": [
       [
        "sustainable",
        "可持续的"
       ],
       [
        "commercially feasible",
        "商业上可行的"
       ],
       [
        "product",
        "产品"
       ]
      ]
     },
     {
      "n": 44,
      "key": "J",
      "stmt": "Students benefit from Design Ventura because they can learn about budgeting and marketing in addition to game design.",
      "evidence": "J 段：...the boys had to learn about budgeting and marketing, as well as designing their game.",
      "method": "as well as = in addition to；budgeting and marketing 原词复现；learn about 原词。",
      "words": [
       [
        "budgeting",
        "预算"
       ],
       [
        "marketing",
        "营销"
       ],
       [
        "benefit",
        "获益"
       ]
      ]
     },
     {
      "n": 45,
      "key": "B",
      "stmt": "According to an officer of the Creative Industries Federation, there is difficulty now in recruiting engineers in the UK.",
      "evidence": "B 段：Engineering...also has recruitment problems.（出自联合会首席执行官 John Kampfner）",
      "method": "recruitment problems = difficulty in recruiting engineers；an officer 对应 Chief executive of the Creative Industries Federation。",
      "words": [
       [
        "recruit",
        "招聘"
       ],
       [
        "federation",
        "联合会"
       ],
       [
        "animation",
        "动画"
       ]
      ]
     }
    ]
   }
  },
  {
   "id": "2025-12-1",
   "ym": "2025年12月",
   "set": "第1套",
   "theme": "选择过多困境 · 自行车道之争",
   "cloze": {
    "title": "选词填空 · The paradox of too many choices",
    "source": "选择心理学：选项过多反而导致决策困难",
    "bank": [
     [
      "A",
      "approximately",
      "adv.",
      "大约（干扰项）"
     ],
     [
      "B",
      "case",
      "n.",
      "情况；案例（干扰项）"
     ],
     [
      "C",
      "chance",
      "n.",
      "机会；可能性"
     ],
     [
      "D",
      "confused",
      "adj.",
      "困惑的"
     ],
     [
      "E",
      "crucial",
      "adj.",
      "至关重要的"
     ],
     [
      "F",
      "deposited",
      "v.",
      "存放；沉积（干扰项）"
     ],
     [
      "G",
      "enter",
      "v.",
      "进入"
     ],
     [
      "H",
      "invest",
      "v.",
      "投入（精力）；投资"
     ],
     [
      "I",
      "matter",
      "v.",
      "要紧；有重要影响"
     ],
     [
      "J",
      "presented",
      "v.",
      "面对；呈现（过去分词）"
     ],
     [
      "K",
      "range",
      "n.",
      "范围；一系列"
     ],
     [
      "L",
      "regular",
      "adj.",
      "常规的（干扰项）"
     ],
     [
      "M",
      "seize",
      "v.",
      "抓住（干扰项）"
     ],
     [
      "N",
      "selection",
      "n.",
      "选择；挑选"
     ],
     [
      "O",
      "ultimately",
      "adv.",
      "最终；归根结底"
     ]
    ],
    "paras": [
     [
      "People tend to want as many choices as possible. They believe this will maximize their ",
      26,
      " of making the best decision. But research shows that, when it comes to actually making a ",
      27,
      " from all of these choices, people can become ",
      28,
      " and avoid making a decision altogether. Even worse, when people finally do decide, they are generally less satisfied with their decision and feel more regretful over whatever choice they made."
     ],
     [
      "Why does this happen? Research shows that when people choose from many options, they ",
      29,
      " more in the decision, but feel less confident in their ability to decide well. In other words, when we are ",
      30,
      " with more choices, making the “right” or “correct” decision begins to feel more ",
      31,
      " and, at the same time, more difficult to do. This may contribute to the deep fear that we will make the wrong decision."
     ],
     [
      "How can we solve this problem? I believe this fear could be tempered by putting decisions into perspective. It might help to remember that many of the choices you make, such as what to have for lunch, will not ",
      32,
      " much in the future and that, even more important choices, like accepting a new job, can ",
      33,
      " be changed. It could also help to ",
      34,
      " these situations with clear guidelines and ideas of what you want from the ",
      35,
      " of options, which can narrow the possible choices, and also make you more confident about your ability to make the right decision."
     ]
    ],
    "items": [
     {
      "n": 26,
      "key": "C",
      "word": "chance",
      "pos": "n.",
      "cn": "机会；可能性",
      "slot": "maximize their ___ of making → 名词，后接 of doing",
      "method": "chance of doing sth 表示“做某事的机会”；maximize their chance 即“最大化做出最佳决定的机会”。",
      "evidence": "They believe this will maximize their ___ of making the best decision.",
      "words": [
       [
        "maximize",
        "使最大化"
       ],
       [
        "chance",
        "机会"
       ],
       [
        "decision",
        "决定"
       ]
      ]
     },
     {
      "n": 27,
      "key": "N",
      "word": "selection",
      "pos": "n.",
      "cn": "选择；挑选",
      "slot": "making a ___ from all of these choices → 名词",
      "method": "make a selection from... 意为“从……中做出选择”，与后文 choice 同义复现。",
      "evidence": "...when it comes to actually making a ___ from all of these choices...",
      "words": [
       [
        "selection",
        "选择"
       ],
       [
        "option",
        "选项"
       ],
       [
        "altogether",
        "完全地"
       ]
      ]
     },
     {
      "n": 28,
      "key": "D",
      "word": "confused",
      "pos": "adj.",
      "cn": "困惑的",
      "slot": "become ___ and avoid → 形容词作表语",
      "method": "become 后接形容词；confused（困惑的）与 avoid making a decision 顺承：因困惑而干脆不决定。",
      "evidence": "...people can become ___ and avoid making a decision altogether.",
      "words": [
       [
        "confused",
        "困惑的"
       ],
       [
        "satisfied",
        "满意的"
       ],
       [
        "regretful",
        "懊悔的"
       ]
      ]
     },
     {
      "n": 29,
      "key": "H",
      "word": "invest",
      "pos": "v.",
      "cn": "投入；投资",
      "slot": "they ___ more in the decision → 动词原形",
      "method": "invest more in sth 意为“在某事上投入更多（精力）”；与后文 feel less confident 构成转折。",
      "evidence": "...when people choose from many options, they ___ more in the decision, but feel less confident...",
      "words": [
       [
        "invest",
        "投入"
       ],
       [
        "confident",
        "自信的"
       ],
       [
        "option",
        "选项"
       ]
      ]
     },
     {
      "n": 30,
      "key": "J",
      "word": "presented",
      "pos": "v.",
      "cn": "面对；呈现",
      "slot": "we are ___ with more choices → 被动语态过去分词",
      "method": "be presented with sth 是固定搭配，意为“面对、被提供某事物”；被动结构需过去分词。",
      "evidence": "...when we are ___ with more choices, making the “right” decision begins to feel...",
      "words": [
       [
        "present",
        "呈现"
       ],
       [
        "guideline",
        "指引"
       ],
       [
        "correct",
        "正确的"
       ]
      ]
     },
     {
      "n": 31,
      "key": "E",
      "word": "crucial",
      "pos": "adj.",
      "cn": "至关重要的",
      "slot": "feel more ___ and more difficult → 形容词并列",
      "method": "与 difficult 并列作表语，需形容词；crucial（关键的）描述选对决定的分量。",
      "evidence": "...making the “right” or “correct” decision begins to feel more ___ and, at the same time, more difficult to do.",
      "words": [
       [
        "crucial",
        "关键的"
       ],
       [
        "difficult",
        "困难的"
       ],
       [
        "fear",
        "恐惧"
       ]
      ]
     },
     {
      "n": 32,
      "key": "I",
      "word": "matter",
      "pos": "v.",
      "cn": "要紧；有重要影响",
      "slot": "will not ___ much in the future → 动词原形",
      "method": "matter 作动词意为“要紧、有影响”；will not matter much 即“未来无关紧要”，对应午餐这类小决定。",
      "evidence": "...many of the choices you make, such as what to have for lunch, will not ___ much in the future...",
      "words": [
       [
        "matter",
        "要紧"
       ],
       [
        "perspective",
        "视角"
       ],
       [
        "temper",
        "缓和"
       ]
      ]
     },
     {
      "n": 33,
      "key": "O",
      "word": "ultimately",
      "pos": "adv.",
      "cn": "最终；归根结底",
      "slot": "can ___ be changed → 副词修饰被动结构",
      "method": "句子主干完整，缺副词修饰 can be changed；ultimately 意为“最终仍可改变”。",
      "evidence": "...even more important choices, like accepting a new job, can ___ be changed.",
      "words": [
       [
        "ultimately",
        "最终"
       ],
       [
        "accept",
        "接受"
       ],
       [
        "guideline",
        "指引"
       ]
      ]
     },
     {
      "n": 34,
      "key": "G",
      "word": "enter",
      "pos": "v.",
      "cn": "进入",
      "slot": "help to ___ these situations with → 动词原形",
      "method": "to 后接原形动词；enter these situations with clear guidelines 意为“带着明确指引进入这些情境”。",
      "evidence": "It could also help to ___ these situations with clear guidelines and ideas of what you want...",
      "words": [
       [
        "enter",
        "进入"
       ],
       [
        "guideline",
        "指引"
       ],
       [
        "narrow",
        "缩小"
       ]
      ]
     },
     {
      "n": 35,
      "key": "K",
      "word": "range",
      "pos": "n.",
      "cn": "范围；一系列",
      "slot": "the ___ of options → 名词",
      "method": "the range of options 意为“选项范围”；与后文 narrow the possible choices 呼应。",
      "evidence": "...ideas of what you want from the ___ of options, which can narrow the possible choices...",
      "words": [
       [
        "range",
        "范围"
       ],
       [
        "option",
        "选项"
       ],
       [
        "confident",
        "自信的"
       ]
      ]
     }
    ]
   },
   "match": {
    "title": "段落匹配 · The battle over bike lanes needs a mindset shift",
    "source": "Streetsblog / Slate 等：纽约 Skillman Ave 自行车道与商户争议",
    "paras": [
     [
      "A",
      "Five years ago, the city of Queens, New York, announced that it would be putting bike lanes onto a stretch of Skillman Ave — and removing 116 parking spots. Cyclists loved the plan, but local business owners got very angry. Taking out those parking spots, as they argued at protests and in letters to the city council, would ruin stores and restaurants along Skillman. “Parking here is already a nightmare,” one shouted at a protest rally."
     ],
     [
      "B",
      "But the bike lanes were a done deal, and soon they were in place. Early this year, Jesse Coburn — an investigative writer with Streetsblog New York — wondered whether those predictions of economic collapse came true. So he asked the city's Department of Finance to give him a few years' worth of sales figures for that stretch of Skillman Ave. How had the businesses on that street fared?"
     ],
     [
      "C",
      "Quite well, it turns out. In the year after the bike lanes arrived, businesses on Skillman saw sales rise by 12 percent, compared to 3 percent for Queens in general. What's more, that section of road saw new businesses open, while Queens overall had a net loss."
     ],
     [
      "D",
      "The thing is, the actual merchants along Skillman? They didn't believe it. When Coburn spoke to them and described what he'd found, only a few store owners admitted the lanes had helped. Many still insisted the lanes were killing their part of the city. And emotions ran hot: Someone scattered tacks (大头钉) on the bike lane."
     ],
     [
      "E",
      "This little story turns out to be a fascinating glimpse at the challenges cities face as they try to update their urban infrastructure — to clean up the air, reduce greenhouse emissions, and speed up travel by making towns more bike-friendly. There's a rising amount of data showing that installing bike lanes and making streets more pedestrian-friendly boosts the economic fortunes of a place. Removing cars and parking spots works. But the folks who run local businesses simply aren't convinced, even when their own street performs. Given that sort of mess, can political fights over bike lanes ever end?"
     ],
     [
      "F",
      "In 2013, researchers at New York City's Department of Transportation studied seven stretches of road that had installed bike lanes or created pedestrian-friendly areas. The city analyzed the data for businesses along those routes and found that by the third year, sales grew faster on five of the streets than in the district overall, on average — up to five times faster, in fact."
     ],
     [
      "G",
      "Beyond New York, a survey of research from 23 cities found that bike lanes and pedestrian-friendly design didn't hurt local retail and food stores. (“Fears of disastrous consequences for local businesses are unfounded,” the researchers concluded.) More recent work has shown roughly the same."
     ],
     [
      "H",
      "The truth is that in fairly dense areas, bikes are more efficient at moving people around. You might lose one car driver's business — but you gain shoppers who now can arrive more easily on bikes. “Cyclists and pedestrians are consumers too,” notes Professor Susan Handy. Plus, streets redesigned for bikes and pedestrians tend to become more pleasant places to hang around, so “in a lot of cases, that's created much nicer environments that are really good for those businesses.”"
     ],
     [
      "I",
      "Mom-and-pop shops are usually pretty quick at recognizing situations that will help their bottom lines. So why the blind spot here? Perhaps it's that attention focuses on horror stories — and some merchants do get hit when bike lanes come in."
     ],
     [
      "J",
      "I spoke to Cindy Hughes, a hairdresser in Cambridge, Massachusetts. She said business fell by at least 40 percent when the city removed nearby parking to put in a bike lane. The majority of her customers drive, with many coming from nearby towns. Only a very few have shifted to cycling, and even those almost certainly won't cycle in Boston's snowy winters. So while Hughes supports bike lanes — “cyclists deserve to be safe” — she sees the parking loss as an existential risk. “Look, 90 percent of my customers drive,” she told me. “For our business, the bike lanes are way worse than Covid was.”"
     ],
     [
      "K",
      "For others, the pushback is cultural, says Henry Grabar, a writer for the Slate Magazine. Small business owners are frequently drivers who commute from other parts of the city by car, Grabar points out. They're also often longtime locals. “They tend to be people with deep roots in the city, who have hung around since before the neighborhood became what it is today,” he adds. Driving around town in a car is so normal to them that cycling seems weird and unusual — despite its boost from Covid, when bike sales exploded by 75 percent."
     ],
     [
      "L",
      "Psychology beats all! Who knew, right? The fierce divide between store owners and bike-lane advocates seems similar to our larger culture wars over climate change. If we've learned anything about culture wars, it's that data isn't much good at changing minds."
     ],
     [
      "M",
      "When Janette Sadik-Khan was the head of New York City's Transportation Department back in the early 2000s, she oversaw a rollout of bike lanes — and got angry blowback from residents and business owners who claimed there weren't enough cyclists to justify installing lanes. Now, she notes ironically, the lanes are so full of activity that opponents have turned to claiming the problem is the opposite: There are too many cyclists getting in the way of cars."
     ],
     [
      "N",
      "Maybe bike lanes will always be charged with emotion, until enough of the public is finally concerned about climate change — and it seems reckless to not have them."
     ],
     [
      "O",
      "Crises, after all, have a way of opening people's eyes to possibilities. During Covid, restaurants and cafés lost so much business that cities nationwide began allowing them to build curbside seating areas where people could sit, safely, in the open air. It greatly reduced parking — but because, well, shop owners didn't see any way around it. Customers loved the outdoor seating so much that cities are making it permanent: A New York City study of several streets closed during Covid found storeowners making more than before, and diners enjoying the outdoor lifestyle. If data won't change minds, customers might."
     ]
    ],
    "items": [
     {
      "n": 36,
      "key": "E",
      "stmt": "An increasing amount of data indicates that installing bike lanes raises local business revenues.",
      "evidence": "E 段：There's a rising amount of data showing that installing bike lanes and making streets more pedestrian-friendly boosts the economic fortunes of a place.",
      "method": "rising amount of data = increasing amount of data；boosts the economic fortunes = raises local business revenues。",
      "words": [
       [
        "revenue",
        "营收"
       ],
       [
        "pedestrian-friendly",
        "步行友好的"
       ],
       [
        "infrastructure",
        "基础设施"
       ]
      ]
     },
     {
      "n": 37,
      "key": "K",
      "stmt": "According to a magazine writer, some small business owners' resistance to bike lanes arises from cultural factors.",
      "evidence": "K 段：For others, the pushback is cultural, says Henry Grabar, a writer for the Slate Magazine.",
      "method": "pushback = resistance；cultural = cultural factors；a writer for the Slate Magazine = a magazine writer。",
      "words": [
       [
        "pushback",
        "抵制"
       ],
       [
        "cultural",
        "文化的"
       ],
       [
        "commute",
        "通勤"
       ]
      ]
     },
     {
      "n": 38,
      "key": "C",
      "stmt": "A stretch of Skillman Ave witnessed not only a big increase in sales but also the opening of new businesses.",
      "evidence": "C 段：businesses on Skillman saw sales rise by 12 percent...that section of road saw new businesses open.",
      "method": "sales rise by 12 percent = big increase in sales；new businesses open = opening of new businesses；not only...but also 对应两个事实。",
      "words": [
       [
        "stretch",
        "一段（道路）"
       ],
       [
        "net loss",
        "净减少"
       ],
       [
        "section",
        "路段"
       ]
      ]
     },
     {
      "n": 39,
      "key": "O",
      "stmt": "When people have no way out in crises, they are more likely to embrace changes.",
      "evidence": "O 段：Crises, after all, have a way of opening people's eyes to possibilities...shop owners didn't see any way around it...making outdoor seating permanent.",
      "method": "crises 原词；didn't see any way around it = have no way out；opening eyes to possibilities = embrace changes。",
      "words": [
       [
        "crisis",
        "危机"
       ],
       [
        "permanent",
        "永久的"
       ],
       [
        "outdoor seating",
        "户外座位"
       ]
      ]
     },
     {
      "n": 40,
      "key": "G",
      "stmt": "According to one survey, city design with bike lanes and pedestrian space did not negatively impact local businesses.",
      "evidence": "G 段：a survey of research from 23 cities found that bike lanes and pedestrian-friendly design didn't hurt local retail and food stores.",
      "method": "survey 原词；didn't hurt = did not negatively impact；retail and food stores = local businesses。",
      "words": [
       [
        "survey",
        "调查"
       ],
       [
        "retail",
        "零售"
       ],
       [
        "unfounded",
        "无根据的"
       ]
      ]
     },
     {
      "n": 41,
      "key": "D",
      "stmt": "Despite increased business activity on Skillman Ave, many store owners insisted the bike lanes were destroying their area.",
      "evidence": "D 段：Many still insisted the lanes were killing their part of the city.",
      "method": "insisted 原词复现；killing their part of the city = destroying their area；Despite 对应前文 C 段销售增长。",
      "words": [
       [
        "merchant",
        "商户"
       ],
       [
        "insist",
        "坚称"
       ],
       [
        "emotion",
        "情绪"
       ]
      ]
     },
     {
      "n": 42,
      "key": "L",
      "stmt": "In a war of culture, data does not help much in changing people's minds.",
      "evidence": "L 段：If we've learned anything about culture wars, it's that data isn't much good at changing minds.",
      "method": "culture wars = war of culture；isn't much good = does not help much；changing minds 原词。",
      "words": [
       [
        "culture war",
        "文化之争"
       ],
       [
        "advocate",
        "支持者"
       ],
       [
        "divide",
        "分歧"
       ]
      ]
     },
     {
      "n": 43,
      "key": "J",
      "stmt": "A businesswoman said her business dropped sharply when parking space gave way to a bike lane, because most of her customers came by car.",
      "evidence": "J 段：She said business fell by at least 40 percent when the city removed nearby parking to put in a bike lane...90 percent of my customers drive.",
      "method": "fell by 40 percent = dropped sharply；removed parking = parking space gave way；customers drive = came by car；hairdresser Cindy Hughes 即 businesswoman。",
      "words": [
       [
        "parking",
        "停车位"
       ],
       [
        "existential",
        "生死攸关的"
       ],
       [
        "customer",
        "顾客"
       ]
      ]
     },
     {
      "n": 44,
      "key": "A",
      "stmt": "Local business owners on Skillman Ave argued that their businesses would be ruined when parking spots were replaced by bike lanes.",
      "evidence": "A 段：local business owners got very angry...would ruin stores and restaurants along Skillman.",
      "method": "ruin stores and restaurants = businesses would be ruined；argued 对应抗议与市政来信；removing parking spots 对应 replaced by bike lanes。",
      "words": [
       [
        "protest",
        "抗议"
       ],
       [
        "council",
        "市政委员会"
       ],
       [
        "nightmare",
        "噩梦"
       ]
      ]
     },
     {
      "n": 45,
      "key": "H",
      "stmt": "People may find it more pleasant to wander around streets redesigned for cycling and walking.",
      "evidence": "H 段：streets redesigned for bikes and pedestrians tend to become more pleasant places to hang around.",
      "method": "redesigned 原词；more pleasant places to hang around = more pleasant to wander around；bikes and pedestrians = cycling and walking。",
      "words": [
       [
        "redesign",
        "重新设计"
       ],
       [
        "hang around",
        "闲逛"
       ],
       [
        "efficient",
        "高效的"
       ]
      ]
     }
    ]
   }
  },
  {
   "id": "2026-06-1",
   "ym": "2026年6月",
   "set": "第1套",
   "theme": "工业革命生活水平之争 · 新西兰大堡礁岛观星之旅",
   "cloze": {
    "title": "选词填空 · The Industrial Revolution and living standards",
    "source": "选词：经济史争论；匹配：Great Barrier Island 游记（Dark Sky Sanctuary）",
    "bank": [
     [
      "A",
      "available",
      "adj.",
      "可获得的；可用的"
     ],
     [
      "B",
      "deteriorating",
      "",
      ""
     ],
     [
      "C",
      "earned",
      "v.",
      "赚得；挣得"
     ],
     [
      "D",
      "effect",
      "n.",
      "影响；效果"
     ],
     [
      "E",
      "enhance",
      "",
      ""
     ],
     [
      "F",
      "exactly",
      "adv.",
      "确切地；正好"
     ],
     [
      "G",
      "exhausting",
      "adj.",
      "耗费精力的；彻底的"
     ],
     [
      "H",
      "experience",
      "",
      ""
     ],
     [
      "I",
      "increased",
      "v.",
      "增加；提高"
     ],
     [
      "J",
      "interpret",
      "v.",
      "阐释；解释"
     ],
     [
      "K",
      "occurred",
      "v.",
      "发生"
     ],
     [
      "L",
      "peculiar",
      "",
      ""
     ],
     [
      "M",
      "probably",
      "",
      ""
     ],
     [
      "N",
      "squeezed",
      "v.",
      "榨取；挤出"
     ],
     [
      "O",
      "typically",
      "adv.",
      "通常；一般"
     ]
    ],
    "paras": [
     [
      "One of the biggest controversies over the Industrial Revolution is how it affected the working class. The oldest debates were over whether the standards of living rose or fell. Those that believed they fell claimed that the capitalists",
      26,
      " every ounce of surplus they could from the working class. Those that believed the standards of living rose claimed that the environment was consumer-friendly, with more and more goods ",
      27,
      " to the working class every year. Today's historians agree that overall, the standards of living ",
      28,
      ". They do not agree, however, on when this improvement ",
      29,
      ". In an effort to solve this controversy, historians have attempted to define ",
      30,
      " what \"standard of living\" means. They all seem to agree that it should mean happiness, but happiness is impossible to measure. Instead, historians ",
      31,
      " use \"real income\" as the measure for the standards of living. Real income is money ",
      32,
      " and then adjusted according to the cost of living. However, it does not take into account unemployment, pollution, health, life expectancy, or free time. After ",
      33,
      " debate and analysis of the average income, historians have agreed to disagree on whether there was rapid or slow economic growth during the Industrial Revolution. Instead, they have decided to ",
      34,
      " how the Industrial Revolution was affected by other events. They have determined that the Industrial Revolution had an overall positive ",
      35,
      ", but it quite possibly was neutralized by negative events such as wars, high taxes, and rapid population growth."
     ]
    ],
    "items": [
     {
      "n": 26,
      "key": "N",
      "word": "squeezed",
      "pos": "v.",
      "cn": "榨取；挤出",
      "slot": "capitalists ___ every ounce...from → 谓语用过去式",
      "method": "squeeze...from 意为“从……榨取”；资本家榨取工人阶级剩余价值，与 fell 的过去时语境一致。",
      "evidence": "Those that believed they fell claimed that the capitalists ___ every ounce of surplus they could from the working class.",
      "words": [
       [
        "squeeze",
        "榨取"
       ],
       [
        "surplus",
        "剩余价值"
       ],
       [
        "working class",
        "工人阶级"
       ]
      ]
     },
     {
      "n": 27,
      "key": "A",
      "word": "available",
      "pos": "adj.",
      "cn": "可获得的；可用的",
      "slot": "goods ___ to the working class → 后置定语",
      "method": "available to sb 意为“可供某人使用”；with + 宾语 + 形容词/过去分词构成伴随结构。",
      "evidence": "...with more and more goods ___ to the working class every year.",
      "words": [
       [
        "available",
        "可获得的"
       ],
       [
        "consumer-friendly",
        "对消费者友好的"
       ],
       [
        "working class",
        "工人阶级"
       ]
      ]
     },
     {
      "n": 28,
      "key": "I",
      "word": "increased",
      "pos": "v.",
      "cn": "增加；提高",
      "slot": "standards of living ___ → 谓语过去式",
      "method": "与后文 improvement 语义一致，指生活水平提高；全文讨论历史争论，用一般过去时 increased。",
      "evidence": "Today's historians agree that overall, the standards of living ___.",
      "words": [
       [
        "standard of living",
        "生活水平"
       ],
       [
        "improvement",
        "提高"
       ],
       [
        "historian",
        "历史学家"
       ]
      ]
     },
     {
      "n": 29,
      "key": "K",
      "word": "occurred",
      "pos": "v.",
      "cn": "发生",
      "slot": "when this improvement ___ → 从句谓语过去式",
      "method": "occur 意为“发生”；when 引导从句，与过去时一致，选 occurred。",
      "evidence": "They do not agree, however, on when this improvement ___.",
      "words": [
       [
        "occur",
        "发生"
       ],
       [
        "improvement",
        "改善"
       ],
       [
        "controversy",
        "争论"
       ]
      ]
     },
     {
      "n": 30,
      "key": "F",
      "word": "exactly",
      "pos": "adv.",
      "cn": "确切地；正好",
      "slot": "define ___ what... → 副词修饰 define",
      "method": "define exactly what 意为“精确定义……的含义”；副词修饰动词 define。",
      "evidence": "historians have attempted to define ___ what \"standard of living\" means.",
      "words": [
       [
        "exactly",
        "确切地"
       ],
       [
        "define",
        "定义"
       ],
       [
        "measure",
        "衡量"
       ]
      ]
     },
     {
      "n": 31,
      "key": "O",
      "word": "typically",
      "pos": "adv.",
      "cn": "通常；一般",
      "slot": "historians ___ use → 副词修饰 use",
      "method": "typically 意为“通常、一般”，描述历史学家惯常采用的衡量方式。",
      "evidence": "Instead, historians ___ use \"real income\" as the measure for the standards of living.",
      "words": [
       [
        "typically",
        "通常"
       ],
       [
        "real income",
        "实际收入"
       ],
       [
        "measure",
        "衡量标准"
       ]
      ]
     },
     {
      "n": 32,
      "key": "C",
      "word": "earned",
      "pos": "v.",
      "cn": "赚得；挣得",
      "slot": "money ___ and then adjusted → 过去分词作后置定语",
      "method": "money earned 意为“挣来的钱”；与 adjusted 并列，均为过去分词修饰 money。",
      "evidence": "Real income is money ___ and then adjusted according to the cost of living.",
      "words": [
       [
        "earn",
        "赚得"
       ],
       [
        "adjust",
        "调整"
       ],
       [
        "cost of living",
        "生活成本"
       ]
      ]
     },
     {
      "n": 33,
      "key": "G",
      "word": "exhausting",
      "pos": "adj.",
      "cn": "耗费精力的；彻底的",
      "slot": "after ___ debate → 形容词修饰 debate",
      "method": "exhausting debate and analysis 指“费尽心力的争论与分析”；形容词修饰名词 debate。",
      "evidence": "After ___ debate and analysis of the average income, historians have agreed to disagree...",
      "words": [
       [
        "exhausting",
        "耗力的"
       ],
       [
        "analysis",
        "分析"
       ],
       [
        "economic growth",
        "经济增长"
       ]
      ]
     },
     {
      "n": 34,
      "key": "J",
      "word": "interpret",
      "pos": "v.",
      "cn": "阐释；解释",
      "slot": "decided to ___ how... → 动词原形",
      "method": "interpret how... 意为“阐释……如何”；不定式 to 后接动词原形。",
      "evidence": "Instead, they have decided to ___ how the Industrial Revolution was affected by other events.",
      "words": [
       [
        "interpret",
        "阐释"
       ],
       [
        "event",
        "事件"
       ],
       [
        "neutralize",
        "抵消"
       ]
      ]
     },
     {
      "n": 35,
      "key": "D",
      "word": "effect",
      "pos": "n.",
      "cn": "影响；效果",
      "slot": "positive ___ → 名词",
      "method": "positive effect 意为“积极影响”；have an effect 是固定搭配，选名词 effect。",
      "evidence": "They have determined that the Industrial Revolution had an overall positive ___.",
      "words": [
       [
        "effect",
        "影响"
       ],
       [
        "neutralize",
        "抵消"
       ],
       [
        "population growth",
        "人口增长"
       ]
      ]
     }
    ]
   },
   "match": {
    "title": "段落匹配 · 新西兰大堡礁岛观星之旅",
    "source": "选词：经济史争论；匹配：Great Barrier Island 游记（Dark Sky Sanctuary）",
    "paras": [
     [
      "A",
      "I was glad I had such terrible jetlag. Wide awake at 3:30 am with our nine-year-old daughter on our lodge balcony, I stared for hours at the most incredible night sky I've ever seen before the dawn slowly started to rub out the stars on the horizon and the multiple shooting stars faded away."
     ],
     [
      "B",
      "We were going to my wife's big family reunion in Auckland, New Zealand, but when we found out that Great Barrier Island, just off the coast, had been recently awarded Dark Sky Sanctuary status — a typically remote area that has an \"exceptional or distinguished quality of starry nights\" — we thought it would be the perfect place to relax before our busy schedule. It's the first island and only the fourth location in the world to achieve this status."
     ],
     [
      "C",
      "After a 28-hour flight with two travel-sick children, our hearts sank when we saw the tiny twin engine 10-seater that was to take us the 90 km across the Hauraki Gulf to Great Barrier Island. But we needn't have worried. Whether it was the gravity force of the plane climbing or the noise of the engine, it put our three-year-old daughter instantly to sleep until we bumped down on the grass at Claris Airport. Our first empty sick bag against all the odds... Things were looking up."
     ],
     [
      "D",
      "Great Barrier Island has no public facilities and the 950 people living there (though only about half permanently) rely on solar and wind energy, and bottled gas for cooking. There are no streetlights. There are no cash machines or banks. The police force comprises a husband and wife, and there's one postman. It's not just the lack of light but the lack of noise that's so delightful on this unique and gorgeous scene. It was first discovered by East Polynesians about 700 years ago and the Maori name for the island is Aotea. Captain Cook gave the island its European name, because it acts as a barrier between the Pacific and the Hauraki Gulf."
     ],
     [
      "E",
      "The climate here is subtropical like Auckland's. The island boasts a beautiful wilderness with dense forests, glorious, unspoilt sandy beaches and plenty of bays and a few mountainous areas where there are good walking tracks among the wetlands and valleys. You can birdwatch, dive, surf and boat. The best beaches are on the eastern side of the island where the surf is better, too. The sheltered western side is where you'll find the best diving and boating. Lots of people come here for the fantastic fishing spots around the island. Like a lot of spots in New Zealand, there are whale- watching trips and you might just catch sight of sharks."
     ],
     [
      "F",
      "It's rare to find an island that really does feel undiscovered —— but this is it. When one of my wife's relations, who comes here regularly, found out that we'd been there, he whispered to us, only half-joking: \"Shh —— don't tell anyone!\" The locals are a relaxed and friendly bunch —— a lot of them told us that it's like what Waiheke Island (now in effect a suburb of Auckland) was in the 1970s when it was a commune of artists and people wanting to escape the city."
     ],
     [
      "G",
      "Our guide for some of our stay was the inestimable Hilde Hoven, a Dark Sky ambassador who runs Good Heavens with Deborah Kilgallon and Orla Cumisky. They bring their Dobsonian telescope and beanbags (it's hard work staring up wide-eyed in wonder without neck support) and, our elder daughter was glad to hear, hot chocolate to wherever you are on the island. \"It's odd but when the light readings were done,\" said Hilde, explaining how the island was awarded its special status, \"they found there was more light pollution on the northern side coming from Fiji, which is about 3,000 km away, than Auckland to the south. It's pretty dark!\""
     ],
     [
      "H",
      "Beginning their astronomical PowerPoint demonstration using a green laser pointer, Hilde and Orla showed us the Messier 4 spherical cluster with white dwarf stars, Saturn and its rings, the Southern Cross and the Milky Way, which stretched across the sky. Our daughter was especially taken with Hilde's narrating of the Maori myth of Māui's fish hook to explain the shape of Scorpius. In the fable, Māui hauled the North Island of New Zealand from the bottom of the ocean with his hook."
     ],
     [
      "I",
      "We stayed at Mount St Paul's Estate, a luxurious lodge run by the friendly Chris and Teara, both from Canada. Teara used to be a chef at the Langham in Auckland and so dinner, eaten around a huge circular table (made of one of the most ancient trees in the world), was every bit as mouth-watering as you'd expect. Eating pancakes on the balcony overlooking the unspoilt white sandy beach was a great way to start the day."
     ],
     [
      "J",
      "Another highlight was an hour-long walk to Kaitoke hot pools in the centre of the island, through wetlands and a forest, where we whiled away a good hour sitting in the pools shaded from the heat by layers of delicate umbrella-like plants."
     ],
     [
      "K",
      "We also loved visiting the potter Sarah Harrison, who showed us round her studio at Shoal Bay harbour, and her many pots and jugs, plates and bowls and colourful mosaics. In her work, she also uses a lot of materials found on the beach. Our elder daughter loved the gorgeous hidden pool at Medlands beach where the water is separated from the sea in a private rock pool. Other high points were the ancient pohutukawa trees and the incredible views of Okiwi Basin and Whangapoua beach from the top of Windy Canyon, just a 10-minute hike through a narrow valley up some steep wooden steps on the eastern side of the island."
     ],
     [
      "L",
      "Apparently the island council turned down famous musician Paul McCartney's application to buy a property at Great Barrier Island because of the unwelcome attention he would have brought. You can see why he wanted to come here; equally, the island knows exactly what kind of star watching it prefers."
     ]
    ],
    "items": [
     {
      "n": 36,
      "key": "C",
      "stmt": "The author's daughter slept throughout the last leg of their flight to Great Barrier Island.",
      "evidence": "C 段：...it put our three-year-old daughter instantly to sleep until we bumped down on the grass at Claris Airport.",
      "method": "three-year-old daughter slept throughout the flight = put daughter instantly to sleep；last leg 对应降落前的最后一程。",
      "words": [
       [
        "jetlag",
        "时差"
       ],
       [
        "bump down",
        "降落"
       ],
       [
        "instantly",
        "立刻"
       ]
      ]
     },
     {
      "n": 37,
      "key": "I",
      "stmt": "The lodge where the author stayed provided very delicious food.",
      "evidence": "I 段：...dinner...was every bit as mouth-watering as you'd expect.",
      "method": "very delicious food = mouth-watering；lodge 对应 Mount St Paul's Estate。",
      "words": [
       [
        "lodge",
        "旅馆"
       ],
       [
        "mouth-watering",
        "令人垂涎的"
       ],
       [
        "chef",
        "厨师"
       ]
      ]
     },
     {
      "n": 38,
      "key": "E",
      "stmt": "Many people are attracted to Great Barrier Island because of the incredible fishing sites around it.",
      "evidence": "E 段：Lots of people come here for the fantastic fishing spots around the island.",
      "method": "attracted to = come here for；fantastic fishing spots = incredible fishing sites。",
      "words": [
       [
        "fishing spot",
        "垂钓点"
       ],
       [
        "wilderness",
        "荒野"
       ],
       [
        "subtropical",
        "亚热带的"
       ]
      ]
     },
     {
      "n": 39,
      "key": "L",
      "stmt": "A well-known artist failed to purchase a house on Great Barrier Island.",
      "evidence": "L 段：...the island council turned down famous musician Paul McCartney's application to buy a property...",
      "method": "failed to purchase = turned down application to buy a property；well-known artist 对应 famous musician。",
      "words": [
       [
        "turn down",
        "拒绝"
       ],
       [
        "property",
        "房产"
       ],
       [
        "application",
        "申请"
       ]
      ]
     },
     {
      "n": 40,
      "key": "A",
      "stmt": "Unable to fall asleep after a long flight, the author was pleased to enjoy the most gorgeous view of the night sky in his life.",
      "evidence": "A 段：Wide awake at 3:30 am...I stared for hours at the most incredible night sky I've ever seen...",
      "method": "Unable to fall asleep = wide awake at 3:30 am；enjoy the gorgeous night sky = stared at the incredible night sky。",
      "words": [
       [
        "night sky",
        "夜空"
       ],
       [
        "jetlag",
        "时差"
       ],
       [
        "shooting star",
        "流星"
       ]
      ]
     },
     {
      "n": 41,
      "key": "F",
      "stmt": "Great Barrier Island is compared to another island which attracted a lot of artists and people who wished to stay away from city life half a century ago.",
      "evidence": "F 段：...it's like what Waiheke Island...was in the 1970s when it was a commune of artists and people wanting to escape the city.",
      "method": "compared to another island = like what Waiheke Island was；artists and people escaping city 原词对应。",
      "words": [
       [
        "commune",
        "社群"
       ],
       [
        "escape",
        "逃离"
       ],
       [
        "undiscovered",
        "未被发现的"
       ]
      ]
     },
     {
      "n": 42,
      "key": "J",
      "stmt": "One most memorable part of the author's visit to Great Barrier Island was a one-hour walk to its centre's hot springs.",
      "evidence": "J 段：Another highlight was an hour-long walk to Kaitoke hot pools in the centre of the island...",
      "method": "most memorable part = another highlight；one-hour walk to hot springs = hour-long walk to hot pools。",
      "words": [
       [
        "highlight",
        "亮点"
       ],
       [
        "hot pool",
        "温泉池"
       ],
       [
        "wetland",
        "湿地"
       ]
      ]
     },
     {
      "n": 43,
      "key": "B",
      "stmt": "Great Barrier Island has officially been recognized for its extraordinary starry nights.",
      "evidence": "B 段：...had been recently awarded Dark Sky Sanctuary status...\"exceptional or distinguished quality of starry nights\".",
      "method": "officially recognized = awarded status；extraordinary starry nights 对应 exceptional quality of starry nights。",
      "words": [
       [
        "sanctuary",
        "保护区"
       ],
       [
        "starry night",
        "星空"
       ],
       [
        "status",
        "地位"
       ]
      ]
     },
     {
      "n": 44,
      "key": "D",
      "stmt": "Great Barrier Island is not connected to any public power supply lines.",
      "evidence": "D 段：Great Barrier Island has no public facilities...rely on solar and wind energy...There are no streetlights.",
      "method": "not connected to public power supply = no public facilities、rely on solar and wind energy（无公共电网）。",
      "words": [
       [
        "solar energy",
        "太阳能"
       ],
       [
        "wind energy",
        "风能"
       ],
       [
        "facility",
        "设施"
       ]
      ]
     },
     {
      "n": 45,
      "key": "G",
      "stmt": "It is strange that light pollution on Great Barrier Island mainly comes from a faraway island to the north.",
      "evidence": "G 段：...there was more light pollution on the northern side coming from Fiji, which is about 3,000 km away...",
      "method": "strange = It's odd；mainly comes from a faraway island to the north = light pollution coming from Fiji to the north。",
      "words": [
       [
        "light pollution",
        "光污染"
       ],
       [
        "ambassador",
        "大使"
       ],
       [
        "telescope",
        "望远镜"
       ]
      ]
     }
    ]
   }
  }
 ];
