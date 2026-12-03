# -*- coding: utf-8 -*-
"""六级写作 51 道（2016.6–2023.12）：同一套 9 句骨架，7 个名词。"""
SIX = []

def add(y, p, cn, en, typ, kind, f, z, open_="", name=""):
    SIX.append(dict(y=y, p=p, cn=cn, en=en, typ=typ, kind=kind, f=f, z=z, open=open_, name=name))

# ================= 2016.6 =================
add("2016.6", "卷一", "机器人的使用", "a short essay on the use of robots. Try to imagine what will happen when more and more robots take the place of human beings in industry as well as people's daily lives.",
    "想象·影响", "A",
    {"N1": "the use of robots", "N2": "who still decides what work is worth doing", "N3": "the hours a machine gives back", "N4": "the worker whose skill nobody asks for any more", "N5": "one task a week still done by hand", "N6": "a training hour paid by the employer", "N7": "a written rule about who checks the machine"},
    {"N1": "机器人的使用", "N2": "谁还在决定什么工作值得做", "N3": "机器替我们省下的那些小时", "N4": "再没人问起手艺的那个工人", "N5": "每周仍有一件事用手做", "N6": "雇主出钱的一小时培训", "N7": "写明由谁检查机器的一条规矩"},
    open_="Few students have seen a factory floor, but most of them have already met a machine that answers questions.")

add("2016.6", "卷二", "在线教育", "a short essay on e-learning. Try to imagine what will happen when more and more people study online instead of attending school.",
    "想象·影响", "A",
    {"N1": "e-learning", "N2": "whether anyone is still awake on the other side", "N3": "the lecture you can replay at midnight", "N4": "the question that never gets asked in a chat box", "N5": "one class a week with the camera on", "N6": "a fixed hour when the teacher answers questions", "N7": "a study group of four that meets offline"},
    {"N1": "在线教育", "N2": "屏幕那头是不是还有人醒着", "N3": "半夜还能重播的那堂课", "N4": "在聊天框里始终没问出口的问题", "N5": "每周一次必须开摄像头的那节课", "N6": "老师固定答疑的那一个小时", "N7": "四个人线下见面的学习小组"},
    open_="The first term of online classes taught students more about Wi-Fi than about their subjects.")

add("2016.6", "卷三", "生活在虚拟世界", "a short essay on living in the virtual world. Try to imagine what will happen when people spend more and more time in the virtual world instead of interacting in the real world.",
    "想象·影响", "A",
    {"N1": "living in the virtual world", "N2": "what is left of a friendship that never meets", "N3": "the company you can find at three in the morning", "N4": "the conversation that ends when the screen goes dark", "N5": "one evening a week with the phone in a drawer", "N6": "a meal where nobody photographs the food", "N7": "a standing appointment with one real friend"},
    {"N1": "生活在虚拟世界", "N2": "一段从不见面的友情还剩下什么", "N3": "凌晨三点也能找到的陪伴", "N4": "屏幕一黑就结束的那场聊天", "N5": "每周一个晚上把手机放进抽屉", "N6": "一顿没人拍菜的饭", "N7": "和一个真实朋友固定不变的约"},
    open_="A student can now spend a whole weekend online and call it a social life.")

# ================= 2016.12 =================
add("2016.12", "卷一", "创新的重要性", "a short essay on innovation. Your essay should include the importance of innovation and measures to be taken to encourage innovation.",
    "重要性+措施", "A",
    {"N1": "innovation", "N2": "who is allowed to fail twice", "N3": "the bright idea itself", "N4": "the year a good idea waits for a signature", "N5": "a small budget nobody has to justify", "N6": "a monthly hour when staff show what did not work", "N7": "a rule that a first attempt may fail"},
    {"N1": "创新", "N2": "谁被允许失败两次", "N3": "那个聪明的点子本身", "N4": "一个好点子等签字等掉的那一年", "N5": "一笔不用解释用途的小预算", "N6": "每月一小时，讲自己没做成的事", "N7": "写明第一次可以失败的一条规矩"},
    open_="Every university now has an innovation centre; very few have a rule about failure.")

add("2016.12", "卷二", "创造", "a short essay on creation. Your essay should include the importance of creation and measures to be taken to encourage creation.",
    "重要性+措施", "A",
    {"N1": "creation", "N2": "how much empty time a person is given", "N3": "the talent people are born with", "N4": "the afternoon that is booked solid from Monday", "N5": "two unbooked hours a week", "N6": "a notebook that is never shown to a supervisor", "N7": "a class where the mark is not given"},
    {"N1": "创造", "N2": "一个人能被给多少空白时间", "N3": "人与生俱来的天赋", "N4": "从周一起就被排满的那个下午", "N5": "每周两小时不排任何事", "N6": "一本不给导师看的本子", "N7": "一门不打分的课"},
    open_="Creation is talked about at every opening ceremony and scheduled into almost no timetable.")

add("2016.12", "卷三", "发明", "a short essay on invention. Your essay should include the importance of invention and measures to be taken to encourage invention.",
    "重要性+措施", "A",
    {"N1": "invention", "N2": "whether a workshop is open after six", "N3": "the patent at the end of it", "N4": "the idea that dies in a form nobody reads", "N5": "a workshop open until ten", "N6": "one technician who answers questions", "N7": "a form of two pages instead of twenty"},
    {"N1": "发明", "N2": "六点以后车间还开不开", "N3": "最后拿到的那张专利", "N4": "死在一张没人看的表格里的想法", "N5": "开到晚上十点的车间", "N6": "一个能回答问题的技术员", "N7": "两页而不是二十页的申请表"},
    open_="Most student inventions stop at the form, not at the idea.")

# ================= 2017.6 =================
add("2017.6", "卷一", "读职校还是读大学", "Suppose you are asked to give advice on whether to attend a vocational college or a university, write an essay to state your opinion.",
    "观点·二选一", "A",
    {"N1": "a vocational college and a university", "N2": "what you want to be able to do at thirty", "N3": "the salary of the first job", "N4": "the three years nobody can give back", "N5": "a list of jobs you would actually take", "N6": "one graduate of each path you have met", "N7": "a plan for the money"},
    {"N1": "职校与大学", "N2": "三十岁时你想能做什么", "N3": "第一份工作的工资", "N4": "谁也拿不回来的那三年", "N5": "一张你真会去做的岗位清单", "N6": "两条路上各认识的一个毕业生", "N7": "一份关于钱的计划"},
    open_="Every June, thousands of families make this decision in a week.")

add("2017.6", "卷二", "学文科还是学理科", "Suppose you are asked to give advice on whether to major in humanities or science, write an essay to state your opinion.",
    "观点·二选一", "A",
    {"N1": "humanities and science", "N2": "the kind of question you want to live with", "N3": "the employment rate printed in the newspaper", "N4": "the subject you drop and never read again", "N5": "one course from the other side", "N6": "a teacher you can ask a stupid question", "N7": "a plan for the second year"},
    {"N1": "文科与理科", "N2": "你愿意长期带着哪一类问题生活", "N3": "报纸上印的那个就业率", "N4": "被你丢掉、再也不读的那门课", "N5": "对面学科的一门课", "N6": "一个你可以问蠢问题的老师", "N7": "一份关于大二的计划"},
    open_="The choice looks like a choice between two buildings; it is closer to a choice between two habits of mind.")

add("2017.6", "卷三", "国内读大学还是出国", "Suppose you are asked to give advice on whether to attend college at home or abroad, write an essay to state your opinion.",
    "观点·二选一", "A",
    {"N1": "college at home and college abroad", "N2": "how much of the week you spend alone", "N3": "the name on the diploma", "N4": "the year of listening without speaking", "N5": "one local friend rather than ten classmates", "N6": "a call home every Sunday", "N7": "a written plan for the first month"},
    {"N1": "国内读大学与出国读大学", "N2": "你一周里有多少时间是一个人", "N3": "文凭上那个校名", "N4": "只听不说的那一年", "N5": "一个本地朋友，而不是十个同学", "N6": "每周日打一次电话回家", "N7": "写下来的第一个月计划"},
    open_="The brochure shows the campus; it never shows the Sunday afternoon.")

# ================= 2017.12 =================
add("2017.12", "卷一", "尊重别人，才会被尊重", "commenting on the saying \"Respect others, and you will be respected.\"",
    "谚语·评论", "A",
    {"N1": "respect", "N2": "whether you can hear a no without taking it personally", "N3": "good manners in the first five minutes", "N4": "the colleague who stops offering ideas", "N5": "one meeting where the quietest person speaks first", "N6": "a rule against interrupting", "N7": "a habit of repeating the other side before answering"},
    {"N1": "尊重", "N2": "你能不能听完一个“不”而不觉得被冒犯", "N3": "见面头五分钟的礼貌", "N4": "那个不再提意见的同事", "N5": "一次让最安静的人先说的会", "N6": "一条不许打断的规矩", "N7": "回答前先复述对方观点的习惯"},
    open_="Respect is easy in the first five minutes and expensive in the fifth month.")

add("2017.12", "卷二", "帮助别人，你也会被帮助", "commenting on the saying \"Help others, and you will be helped when you are in need.\"",
    "谚语·评论", "A",
    {"N1": "help", "N2": "whether anyone knows what you are good at", "N3": "the favour you did last term", "N4": "the person who never asks because nobody offered", "N5": "one hour a week listed on a public sheet", "N6": "a name and a skill written on a door", "N7": "a habit of asking for help out loud"},
    {"N1": "帮助", "N2": "有没有人知道你擅长什么", "N3": "上学期你帮过的那个忙", "N4": "因为没人开口而一直不问的那个人", "N5": "每周一小时写在公开表上", "N6": "门后写着的名字和特长", "N7": "把“我需要帮忙”说出口的习惯"},
    open_="Everyone says help is free; almost nobody says where to find it.")

add("2017.12", "卷三", "理解别人，才会被理解", "commenting on the saying \"Seek to understand others, and you will be understood.\"",
    "谚语·评论", "A",
    {"N1": "understanding", "N2": "how long you can listen before you explain yourself", "N3": "the sympathy you feel in the first minute", "N4": "the argument that repeats because nobody restates", "N5": "one question asked before any answer", "N6": "a summary of the other side in your own words", "N7": "a ten-minute pause before replying"},
    {"N1": "理解", "N2": "你能在解释自己之前听多久", "N3": "第一分钟里那点同情", "N4": "因为没人复述而反复吵的那场架", "N5": "给答案之前先问的一个问题", "N6": "用自己的话把对方说的重讲一遍", "N7": "回复之前停十分钟"},
    open_="Most quarrels are two people answering questions nobody asked.")

# ================= 2018.6 =================
add("2018.6", "卷一", "商家与消费者之间的信任", "an essay on the importance of building trust between business and consumers.",
    "重要性", "A",
    {"N1": "trust between business and consumers", "N2": "whether the price on the label is the price", "N3": "the refund policy in the contract", "N4": "the customer who reads every line twice", "N5": "one price that does not change at checkout", "N6": "a complaint answered within three days", "N7": "a receipt that says what was actually done"},
    {"N1": "商家与消费者之间的信任", "N2": "标签上的价是不是最后那个价", "N3": "合同里写的退款条款", "N4": "把每行字读两遍的那个顾客", "N5": "一个到结账时不变的价格", "N6": "三天内给出答复的投诉", "N7": "写明到底做了什么的那张单据"},
    open_="A shop can win one sale with a discount and lose a customer with one hidden fee.")

add("2018.6", "卷二", "师生之间的信任", "an essay on the importance of building trust between teachers and students.",
    "重要性", "A",
    {"N1": "trust between teachers and students", "N2": "whether a wrong answer costs you anything", "N3": "the mark at the end of the term", "N4": "the question a student stops asking in week three", "N5": "one office hour that is never cancelled", "N6": "a rule that a wrong answer is not recorded", "N7": "a five-minute talk after every exam"},
    {"N1": "师生之间的信任", "N2": "答错一个问题要不要付代价", "N3": "期末那个分数", "N4": "学生到第三周就不再问的那个问题", "N5": "一次从不取消的答疑时间", "N6": "写明答错不记录的一条规矩", "N7": "每次考后五分钟的谈话"},
    open_="Students do not stop asking because they understand; they stop because of one bad laugh.")

add("2018.6", "卷三", "雇主与员工之间的信任", "an essay on the importance of building trust between employers and employees.",
    "重要性", "A",
    {"N1": "trust between employers and employees", "N2": "whether bad news travels upward", "N3": "the salary paid on time", "N4": "the problem reported only after it breaks", "N5": "a ten-minute meeting every Monday", "N6": "a promise about overtime written down", "N7": "a rule that anyone may stop the line"},
    {"N1": "雇主与员工之间的信任", "N2": "坏消息能不能往上走", "N3": "按时发的工资", "N4": "等到出事才被说出来的问题", "N5": "每周一十分钟的会", "N6": "把加班写下来的承诺", "N7": "任何人可以叫停的一条规矩"},
    open_="A team that hides small problems is saving them up for a large one.")

# ================= 2018.12 =================
add("2018.12", "卷一", "学业与课外活动的平衡", "an essay on how to balance academic study and extracurricular activities.",
    "平衡", "A",
    {"N1": "academic study and extracurricular activities", "N2": "what the week actually contains", "N3": "the activities listed on the resume", "N4": "the reading done at two in the morning", "N5": "two fixed evenings for study", "N6": "one activity chosen and the rest refused", "N7": "a Sunday hour for planning the week"},
    {"N1": "学业与课外活动", "N2": "这一周实际装了些什么", "N3": "简历上列的那些活动", "N4": "凌晨两点才补的阅读", "N5": "两个固定用来学习的晚上", "N6": "只留一个活动，其余全拒", "N7": "周日一小时排下一周"},
    open_="The balanced student is not the one who does everything; it is the one who refused most of it.")

add("2018.12", "卷二", "工作与休闲的平衡", "an essay on how to balance work and leisure.",
    "平衡", "A",
    {"N1": "work and leisure", "N2": "whether rest is scheduled or left over", "N3": "the holiday at the end of the year", "N4": "the evening spent answering messages", "N5": "one evening a week with no screen", "N6": "a fixed time to stop", "N7": "a walk of thirty minutes after dinner"},
    {"N1": "工作与休闲", "N2": "休息是被安排的，还是剩下的", "N3": "年底那个假期", "N4": "用来回消息的那个晚上", "N5": "每周一个不看屏幕的晚上", "N6": "一个固定停下来的时间", "N7": "晚饭后三十分钟的散步"},
    open_="Leisure that is left over is not leisure; it is the gap between two tasks.")

add("2018.12", "卷三", "工作职责与个人兴趣的平衡", "an essay on how to balance job responsibilities and personal interests.",
    "平衡", "A",
    {"N1": "job responsibilities and personal interests", "N2": "how much of yourself is left at six", "N3": "the hobby you keep for the weekend", "N4": "the guitar that has not been touched since March", "N5": "twenty minutes before work", "N6": "one interest that is not for sale", "N7": "a monthly evening kept for it"},
    {"N1": "工作职责与个人兴趣", "N2": "六点以后你还剩下多少自己", "N3": "留到周末的那个爱好", "N4": "从三月起就没碰过的那把吉他", "N5": "上班前的二十分钟", "N6": "一个不出售的兴趣", "N7": "每月留出来的一个晚上"},
    open_="The hobby does not need more time; it needs a place in the week.")

# ================= 2019.6 =================
add("2019.6", "卷一", "学习中动力与方法的重要性", "an essay on the importance of motivation and methods in learning.",
    "重要性", "A",
    {"N1": "motivation and methods in learning", "N2": "what you do in the hour after the plan fails", "N3": "the enthusiasm of the first week", "N4": "the term spent rereading the same chapter", "N5": "a fixed hour and a fixed desk", "N6": "one method tested for two weeks", "N7": "a weekly check of what did not work"},
    {"N1": "学习中的动力与方法", "N2": "计划失败后的那一小时你在做什么", "N3": "第一周的那股热情", "N4": "反复重读同一章的那一学期", "N5": "固定的时间与固定的座位", "N6": "一个只试两周的方法", "N7": "每周检查一次哪里没成"},
    open_="Motivation gets students to the desk; method is what keeps them there after the first week.")

add("2019.6", "卷二", "人际交往中相互理解与尊重", "an essay on the importance of mutual understanding and respect in interpersonal relationships.",
    "重要性", "A",
    {"N1": "mutual understanding and respect", "N2": "whether disagreement can be said out loud", "N3": "the politeness of the first meeting", "N4": "the friend who stopped saying what she thinks", "N5": "one rule about not interrupting", "N6": "a question asked before a judgement", "N7": "a habit of naming the disagreement"},
    {"N1": "相互理解与尊重", "N2": "不同意见能不能说出口", "N3": "初次见面时的客气", "N4": "那个不再说出真实想法的朋友", "N5": "一条不打断别人的规矩", "N6": "下判断之前先问的一个问题", "N7": "把分歧说清楚的习惯"},
    open_="A relationship without open disagreement is not peaceful; it is quiet.")

add("2019.6", "卷三", "职场中的团队精神与沟通", "an essay on the importance of team spirit and communication in the workplace.",
    "重要性", "A",
    {"N1": "team spirit and communication", "N2": "whether bad news reaches the person who can fix it", "N3": "the group photo after the project", "N4": "the task two people were both doing", "N5": "a ten-minute meeting every Monday", "N6": "one page that says who does what", "N7": "a rule that problems are raised the same day"},
    {"N1": "团队精神与沟通", "N2": "坏消息能不能到能解决它的人那里", "N3": "项目结束后那张合影", "N4": "两个人重复做了的那件事", "N5": "每周一十分钟的会", "N6": "写明谁做什么的一页纸", "N7": "当天就提问题的规矩"},
    open_="Most team failures are not failures of effort; they are failures of the same information reaching two people.")

# ================= 2019.12 =================
add("2019.12", "卷一", "社会责任感的培养", "an essay on the importance of having a sense of social responsibility.",
    "重要性", "A",
    {"N1": "a sense of social responsibility", "N2": "what you do when nobody is checking", "N3": "the volunteer hours on the certificate", "N4": "the rubbish left for someone else to sort", "N5": "one hour a week that is not counted", "N6": "a rule about the shared kitchen", "N7": "a habit of putting the chair back"},
    {"N1": "社会责任感", "N2": "没人检查时你会怎么做", "N3": "证书上那些志愿时长", "N4": "留给别人去分类的那袋垃圾", "N5": "每周一小时不记时长的事", "N6": "一条关于公用厨房的规矩", "N7": "把椅子放回去的习惯"},
    open_="Responsibility is what a person does in the ten minutes nobody is watching.")

add("2019.12", "卷二", "家庭责任感的培养", "an essay on the importance of having a sense of family responsibility.",
    "重要性", "A",
    {"N1": "a sense of family responsibility", "N2": "who makes the call nobody wants to make", "N3": "the money sent home", "N4": "the parent who hears from you once a term", "N5": "a call home every Sunday", "N6": "one task at home nobody assigns", "N7": "a fixed week in the holiday for the family"},
    {"N1": "家庭责任感", "N2": "那个谁都不想打的电话由谁打", "N3": "寄回家的钱", "N4": "一学期只接到你一次电话的父母", "N5": "每周日打一次电话回家", "N6": "家里一件没人分配给你的事", "N7": "假期里固定留给家人的一周"},
    open_="Family duty is measured in ordinary weeks, not in festival dinners.")

add("2019.12", "卷三", "社区责任感的培养", "an essay on the importance of having a sense of community responsibility.",
    "重要性", "A",
    {"N1": "a sense of community responsibility", "N2": "who speaks up at the residents' meeting", "N3": "the fee paid every month", "N4": "the corridor light nobody reports", "N5": "one meeting attended per term", "N6": "a name on the list for the shared garden", "N7": "a habit of reporting what is broken"},
    {"N1": "社区责任感", "N2": "业主会上谁开口", "N3": "每月交的那笔费", "N4": "那盏没人报修的走廊灯", "N5": "每学期参加一次会", "N6": "公共花园值班表上的一个名字", "N7": "看到坏了就报的习惯"},
    open_="A community is not held together by the fee; it is held together by the person who reports the light.")
