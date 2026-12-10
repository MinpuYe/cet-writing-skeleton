/* 阅读精练题库：选词填空 + 段落匹配。每套含 cloze（26-35）与 match（36-45） */
var READ_BANK = [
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
 }
];
