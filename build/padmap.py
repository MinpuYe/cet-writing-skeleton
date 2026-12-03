# -*- coding: utf-8 -*-
"""补词表：整串替换（不做后缀拼接，避免语法和标点被打坏）。"""

REPL4 = [
    # 2016.6 感谢信
    ("seven years of school fees and a lift at six in the morning",
     "seven years of school fees and a lift to school at six every morning"),
    ("neither of you ever bought anything for yourself that year",
     "neither of you bought a single thing for yourself that whole year"),
    ("three years of after-class answers", "three years of after-class answers after the last bell"),
    ("the red pen marks on my compositions", "the red pen marks on every composition I handed in"),
    ("the sentence you said when I wanted to give up physics",
     "the one sentence you said the night I wanted to give up physics"),
    ("send you one honest letter every term", "send you one honest letter every single term"),
    # 2017.6 广告（laptop / bicycle）
    ("a battery that still lasts six hours", "a battery that still lasts six hours of classes"),
    ("the charger and a sleeve", "the original charger and a padded sleeve"),
    ("an aluminium frame that weighs almost nothing", "an aluminium frame that weighs almost nothing in the hand"),
    ("gears that still shift cleanly", "gears that still shift cleanly after two years"),
    ("riding to the lab and back", "riding to the lab and back every day"),
    ("last spring", "the spring of last year"),
    # 2018.6 口语能力
    ("five minutes of speaking in every class", "five minutes of speaking in every class every single week"),
    ("one recording a week, played back once", "one recording a week, played back once in class"),
    # 2018.12 出国留学
    ("a call home every Sunday", "a call home every Sunday whatever the time difference"),
    # 2019.6 新闻稿三篇
    ("picked vegetables and weighed them", "picked vegetables in the greenhouse and weighed them in the yard"),
    ("milked a cow by hand", "milked a cow by hand and carried the bucket back"),
    ("show where food actually comes from", "show students where food actually comes from"),
    ("organize two more visits in the spring term", "organize two more visits before the spring term ends"),
    ("repaired the bookshelves in two classrooms", "repaired the bookshelves in two classrooms and painted the doors"),
    ("give the children one more reason to like school", "give the children one more reason to like going to school"),
    ("cleaned the rooms and sorted the medicines", "cleaned the rooms and sorted the medicines with the nurse"),
    # 2019.12 推荐信三篇
    ("a language school with classes of eight", "a language school with classes of eight and a teacher who waits"),
    ("a Chinese programme with weekly one-to-one hours",
     "a Chinese programme with weekly one-to-one hours and a written test"),
    ("getting a straight answer about the fees", "getting a straight answer about the fees before you pay"),
    ("a school where each class has a Chinese co-teacher",
     "a school where every class has a Chinese co-teacher beside you"),
    ("a neighbourhood where nobody speaks English", "a neighbourhood where nobody speaks English to you"),
    ("sorting out the visa paperwork", "sorting out the visa paperwork in your first month"),
    # 2020.9 说明·好处
    ("the word looked up five times", "the word you look up five times a day"),
    ("a list of the words you looked up", "a list of the words you looked up this week"),
    ("the page nobody writes any more", "the page nobody writes anything on any more"),
    ("one slide with one question", "one slide with one question and no bullet points"),
    # 2022.9 申请信
    ("two weeks of English classes every morning", "two weeks of English classes every morning, songs included"),
    ("the lesson plan rather than the enthusiasm", "the lesson plan rather than the enthusiasm I arrive with"),
    ("keeping thirty children in a room for forty minutes",
     "keeping thirty children in one room for forty minutes without a break"),
    # 2023.6 社区服务
    ("the neighbour nobody visits", "the neighbour on the fourth floor nobody visits"),
    ("the timetable rather than the brochure", "the timetable itself rather than the brochure"),
]

REPL6 = [
    ("a small budget nobody has to justify", "a small budget nobody has to justify in advance"),
    ("two unbooked hours a week", "two unbooked hours a week with no phone"),
    ("one technician who answers questions", "one technician who answers questions until ten"),
    ("a form of two pages instead of twenty", "a form of two pages instead of twenty, signed by one person"),
    ("a workshop open until ten", "a workshop open every evening until ten"),
    ("one meeting where the quietest person speaks first",
     "one meeting every month where the quietest person speaks first"),
    ("one question asked before any answer", "one question asked before any answer is given"),
    ("a summary of the other side in your own words", "a written summary of the other side in your own words"),
    ("a ten-minute pause before replying", "a ten-minute pause before you reply"),
    ("the sympathy you feel in the first minute", "the sympathy you feel in the first minute of a story"),
    ("a ten-minute meeting every Monday", "a ten-minute meeting every Monday morning"),
    ("a promise about overtime written down", "a promise about overtime written down and signed"),
    ("a rule that anyone may stop the line", "a rule that anyone on the floor may stop the line"),
    ("one evening a week with no screen", "one evening a week with no screen at all"),
    ("a fixed time to stop", "a fixed time to stop work"),
    ("a walk of thirty minutes after dinner", "a walk of thirty minutes after dinner, every night"),
    ("twenty minutes before work", "twenty minutes before work every morning"),
    ("a question asked before a judgement", "a question asked before any judgement is made"),
    ("a habit of naming the disagreement", "a habit of naming the disagreement out loud"),
    ("the friend who stopped saying what she thinks", "the friend who quietly stopped saying what she thinks"),
    ("one rule about not interrupting", "one rule about not interrupting anyone"),
    ("the politeness of the first meeting", "the politeness of the first meeting only"),
    ("a habit of putting the chair back", "a habit of putting the chair back quietly"),
    ("a call home every Sunday", "a call home every Sunday, however short"),
    ("one task at home nobody assigns", "one task at home that nobody has to assign"),
    ("twenty pages read before sleep", "twenty pages read on paper before sleep"),
    ("a notebook of what you actually understood", "a notebook of what you actually understood, in your own words"),
    ("a five-minute talk before every group task", "a five-minute talk before every group task begins"),
    ("a class where the mark is not given", "a class where the mark is never given"),
    ("a notebook nobody grades", "a notebook that nobody ever grades"),
    ("the good idea at the end of it", "the good idea at the end of the term"),
    ("a rule that a first failure is not recorded", "a rule that a first failure is never recorded"),
    ("a five-minute review after every attempt", "a five-minute review after every single attempt"),
    ("the second attempt that never happens", "the second attempt that never happens at all"),
    ("a habit of reading past the headline", "a habit of reading past the headline before sharing"),
    ("one decision a week left to the child", "one decision a week left entirely to the child"),
    ("a rule that mistakes are discussed, not prevented", "a rule that small mistakes are discussed, not prevented"),
    ("a rule about buying nothing for a month", "a rule about buying nothing new for a month"),
    ("one meal a day eaten without packaging", "one meal a day eaten without any packaging"),
    ("one question about what is actually needed", "one question about what is actually needed first"),
    ("a monthly hour given to one person", "a monthly hour given to one person, not a fund"),
    ("a five-minute check-in every Monday", "a five-minute check-in every Monday morning"),
    ("one page of what is not going well", "one page of what is not going well yet"),
    ("a rule that bad news travels first", "a rule that bad news travels first, without blame"),
    ("a page of notes written by hand", "a page of notes written by hand afterwards"),
    ("a weekly test without the search box", "a weekly test without the search box open"),
    ("a list of tasks with names on it", "a list of tasks with a name beside each one"),
    ("the member who disappears in week three", "the member who quietly disappears in week three"),
    ("the group photo after the project", "the group photo taken after the project"),
    ("whether anyone will do the part nobody wants", "whether anyone will do the part nobody wants at all"),
    ("a question asked before any judgement is made", "a question asked before any judgement is made at all"),
    ("a rule that a first failure is never recorded", "a rule that a first failure is never recorded anywhere"),
    ("a rule that a first failure is not recorded", "a rule that a first failure is never recorded anywhere"),
    ("a question asked before a judgement", "a question asked before any judgement is made at all"),
]


def apply(items, table):
    m = dict(table)
    for d in items:
        for k, v in list(d["f"].items()):
            if v in m:
                d["f"][k] = m[v]
