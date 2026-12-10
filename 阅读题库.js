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
 }
];