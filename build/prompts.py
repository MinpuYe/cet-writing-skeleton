# -*- coding: utf-8 -*-
"""各套真题 Writing 原题（Directions），取自真题 PDF；扫描件按原页录入"""

PROMPTS = {
"2016.6|卷一": "For this part, you are allowed 30 minutes to write a letter to express your thanks to your parents or any family members upon making memorable achievement. You should write at least 120 words but no more than 180 words.",
"2016.6|卷二": "For this part, you are allowed 30 minutes to write a letter to express your thanks to one of your school teachers upon entering college. You should write at least 120 words but no more than 180 words.",

"2016.12|卷一": "For this part, you are allowed 30 minutes to write an essay. Suppose you have two options upon graduation: one is to take a job in a company and the other to go to a graduate school. You are to make a choice between the two. Write an essay to explain the reasons for your choice. You should write at least 120 words but no more than 180 words.",
"2016.12|卷二": "For this part, you are allowed 30 minutes to write an essay. Suppose you have two options upon graduation: one is to work in a state-owned business and the other in a joint venture. You are to make a choice between the two. Write an essay to explain the reasons for your choice. You should write at least 120 words but no more than 180 words.",
"2016.12|卷三": "For this part, you are allowed 30 minutes to write an essay. Suppose you have two options upon graduation: one is to find a job somewhere and the other to start a business of your own. You are to make a decision. Write an essay to explain the reasons for your decision. You should write at least 120 words but no more than 180 words.",

"2017.6|卷一": "For this part, you are allowed 30 minutes to write an advertisement on your campus website to sell a bicycle you used at college. Your advertisement may include its brand, features, condition and price, and your contact information. You should write at least 120 words but no more than 180 words.",
"2017.6|卷二": "For this part, you are allowed 30 minutes to write an advertisement on your campus website to sell some of the course books you used at college. Your advertisement may include a brief description of their content, their condition and price, and your contact information. You should write at least 120 words but no more than 180 words.",
"2017.6|卷三": "For this part, you are allowed 30 minutes to write an advertisement on your campus website to sell a computer you used at college. Your advertisement may include its brand, specifications/features, condition and price, and your contact information. You should write at least 120 words but no more than 180 words.",

"2017.12|卷一": "For this part, you are allowed 30 minutes to write a short essay on how to best handle the relationship between parents and children. You should write at least 120 words but no more than 180 words.",
"2017.12|卷二": "For this part, you are allowed 30 minutes to write a short essay on how to best handle the relationship between teachers and students. You should write at least 120 words but no more than 180 words.",
"2017.12|卷三": "For this part, you are allowed 30 minutes to write a short essay on how to best handle the relationship between doctors and patients. You should write at least 120 words but no more than 180 words.",

"2018.6|卷一": "For this part, you are allowed 30 minutes to write a short essay on the importance of reading ability and how to develop it. You should write at least 120 words but no more than 180 words.",
"2018.6|卷二": "For this part, you are allowed 30 minutes to write a short essay on the importance of writing ability and how to develop it. You should write at least 120 words but no more than 180 words.",
"2018.6|卷三": "For this part, you are allowed 30 minutes to write a short essay on the importance of speaking ability and how to develop it. You should write at least 120 words but no more than 180 words.",

"2018.12|卷一": "For this part, you are allowed 30 minutes to write a short essay on the challenges of living in a big city. You should write at least 120 words but no more than 180 words.",
"2018.12|卷二": "For this part, you are allowed 30 minutes to write a short essay on the challenges of studying abroad. You should write at least 120 words but no more than 180 words.",
"2018.12|卷三": "For this part, you are allowed 30 minutes to write a short essay on the challenges of starting a career after graduation. You should write at least 120 words but no more than 180 words.",

"2019.6|卷一": "For this part, you are allowed 30 minutes to write a news report to your campus newspaper on a visit to a local farm organized by your Student Union. You should write at least 120 words but no more than 180 words.",
"2019.6|卷二": "For this part, you are allowed 30 minutes to write a news report to your campus newspaper on a visit to a Hope elementary school organized by your Student Union. You should write at least 120 words but no more than 180 words.",
"2019.6|卷三": "For this part, you are allowed 30 minutes to write a news report to your campus newspaper on a volunteer activity organized by your Student Union to assist elderly people in the neighborhood. You should write at least 120 words but no more than 180 words.",

"2019.12|卷一": "For this part, you are allowed 30 minutes to write a letter to a foreign friend who wants to teach English in China. Please recommend a city to him. You should write at least 120 words but no more than 180 words.",
"2019.12|卷二": "For this part, you are allowed 30 minutes to write a letter to a foreign friend who wants to learn Chinese. Please recommend a place to him. You should write at least 120 words but no more than 180 words.",
"2019.12|卷三": "For this part, you are allowed 30 minutes to write a letter to a foreign friend who wants to study in China. Please recommend a university to him. You should write at least 120 words but no more than 180 words.",

"2020.7|卷一": "For this part, you are allowed 30 minutes to write an essay on the use of translation apps. You can start your essay with the sentence \"The use of translation apps is becoming increasingly popular.\" You should write at least 120 words but no more than 180 words.",

"2020.9|卷一": "For this part, you are allowed 30 minutes to write an essay on online libraries. You can start your essay with the sentence \"Online libraries are becoming increasingly popular\". You should write at least 120 words but no more than 180 words.",
"2020.9|卷二": "For this part, you are allowed 30 minutes to write an essay on the use of PowerPoint (PPT) in class. You can start your essay with the sentence \"The use of PowerPoint is becoming increasingly popular in class\". You should write at least 120 words but no more than 180 words.",
"2020.9|卷三": "For this part, you are allowed 30 minutes to write an essay on online dictionaries. You can start your essay with the sentence \"Online dictionaries are becoming increasingly popular\". You should write at least 120 words but no more than 180 words.",

"2020.12|卷一": "For this part, you are allowed 30 minutes to write on the topic Changes in the Way of Education. You should write at least 120 words but no more than 180 words.",
"2020.12|卷二": "For this part, you are allowed 30 minutes to write on the topic Changes in the Way of Transportation. You should write at least 120 words but no more than 180 words.",
"2020.12|卷三": "For this part, you are allowed 30 minutes to write on the topic Changes in the Way of Communication. You should write at least 120 words but no more than 180 words.",

"2021.6|卷一": "For this part, you are allowed 30 minutes to write an essay titled \"Are people becoming addicted to technology?\". The statement given below is for your reference. You should write at least 120 words but no more than 180 words. Numerous studies claim that addiction to technology is real and it has the same effect on the brain as drug addiction.",
"2021.6|卷二": "For this part, you are allowed 30 minutes to write an essay titled \"Is technology making people lazy?\". The statement given below is for your reference. You should write at least 120 words but no more than 180 words. Many studies claim that computers distract people, make them lazy thinkers and even lower their work efficiency.",
"2021.6|卷三": "For this part, you are allowed 30 minutes to write an essay titled \"Do violent video games lead to violence?\". The statement given below is for your reference. You should write at least 120 words but no more than 180 words. A growing body of research finds that violent video games can make kids act aggressively in their real world relationships, causing an increase in violence.",

"2021.12|卷一": "Suppose your school is organizing an orientation program to help the freshmen adapt to the new environment and academic studies. You are now to write a proposal, which may include its aim, duration, participants and activities. You will have 30 minutes to write the proposal. You should write at least 120 words but no more than 180 words.",
"2021.12|卷二": "Suppose your university student union is planning to hold a speech contest. You are now to write a proposal for organizing the contest. The proposal may include the topic, aim, procedure and selection of contestants. You will have 30 minutes to write the proposal. You should write at least 120 words but no more than 180 words.",
"2021.12|卷三": "Suppose you have just participated in a school project of collecting used books on campus. You are now to write a report about the project, which may include its aim, organizers, participants and activities. You will have 30 minutes to write the report. You should write at least 120 words but no more than 180 words.",

"2022.6|卷一": "Suppose you are going to write a proposal to your school library for improving its service. You are to write about its current problems and possible solutions to these problems. You will have 30 minutes to write the proposal. You should write at least 120 words but no more than 180 words.",
"2022.6|卷二": "Suppose you are going to write a proposal to your student union for enriching students' extracurricular activities. You are to write about what activities to organize and why. You will have 30 minutes to write the proposal. You should write at least 120 words but no more than 180 words.",
"2022.6|卷三": "Suppose you are going to write a proposal to your school clinic for improving its service. You are to write about its current problems and possible solutions to these problems. You will have 30 minutes to write the proposal. You should write at least 120 words but no more than 180 words.",

"2022.9|卷一": "Suppose your university is selecting some students to teach kids in remote rural areas during the coming vacation. You are now to write an application letter to the university to explain why you want to take part and what you can do for the kids. You will have 30 minutes to write the letter. You should write at least 120 words but no more than 180 words.",

"2023.6|卷一": "Suppose your university is conducting a survey to collect students' opinions of online classes. You are to write a response to the survey about their advantages and disadvantages, and what improvements can be made. You will have 30 minutes for the task. You should write at least 120 words but no more than 180 words.",
"2023.6|卷二": "Suppose the student union of your university is organizing an online discussion on interpersonal relationships. You are to write an essay on ways to maintain a warm and friendly relationship with your classmates and on the benefits of such a relationship. You will have 30 minutes for the task. You should write at least 120 words but no more than 180 words.",
"2023.6|卷三": "Suppose the student union of your university is organizing an online discussion on college students doing community service. You are to write an essay on its benefits and the service you can provide to the community. You will have 30 minutes for the task. You should write at least 120 words but no more than 180 words.",

"2023.12|卷一": "Suppose the university newspaper is inviting submissions from the students for its coming edition on a campus event that has impressed them most. You are now to write an essay for submission. You will have 30 minutes to write the essay. You should write at least 120 words but no more than 180 words.",
"2023.12|卷二": "Suppose the university newspaper is inviting submissions from the students for its coming edition on the recent development in their hometown. You are now to write an essay for submission. You will have 30 minutes to write the essay. You should write at least 120 words but no more than 180 words.",
"2023.12|卷三": "Suppose the university newspaper is inviting submissions from the students for its coming edition on what in their university impresses them most. You are now to write an essay for submission. You will have 30 minutes to write the essay. You should write at least 120 words but no more than 180 words.",

"2024.6|卷一": "Suppose your university is seeking students' opinions on whether university libraries should be open to the public. You are now to write an essay to express your view. You will have 30 minutes for the task. You should write at least 120 words but no more than 180 words.",
"2024.6|卷二": "Suppose your university is seeking students' opinions on whether university sports facilities should be open to the public. You are now to write an essay to express your view. You will have 30 minutes for the task. You should write at least 120 words but no more than 180 words.",
"2024.6|卷三": "Suppose your university is seeking students' opinions on whether university canteens should be open to the public. You are now to write an essay to express your view. You will have 30 minutes for the task. You should write at least 120 words but no more than 180 words.",

"2022.12|卷一": "In this task, you are to write an essay on the importance of developing a healthy lifestyle among college students. You will have 30 minutes for the task. You should write at least 120 words but no more than 180 words.",
"2022.12|卷二": "In this task, you are to write an essay on the role of physical exercise in achieving success at college. You will have 30 minutes for the task. You should write at least 120 words but no more than 180 words.",
"2022.12|卷三": "In this task, you are to write an essay on the necessity of developing social skills for college students. You will have 30 minutes for the task. You should write at least 120 words but no more than 180 words.",
}

# 题干中文（题意）：目前只给需要的一批；没有条目的题就不显示中文行
PROMPTS_ZH = {
    "2022.12|卷一": "本次任务：写一篇短文，谈大学生养成健康生活方式的重要性。时间 30 分钟，不少于 120 词、不超过 180 词。",
    "2022.12|卷二": "本次任务：写一篇短文，谈体育锻炼在大学生取得学业成功中所起的作用。时间 30 分钟，不少于 120 词、不超过 180 词。",
    "2022.12|卷三": "本次任务：写一篇短文，谈大学生培养社交能力的必要性。时间 30 分钟，不少于 120 词、不超过 180 词。",
}

# 卷次更正：早期录入时按主题排序，与真题实际第几套不一致
PAPERFIX = {
    ("2017.6", "卷一"): "卷三", ("2017.6", "卷二"): "卷一", ("2017.6", "卷三"): "卷二",
    ("2019.12", "卷一"): "卷二", ("2019.12", "卷二"): "卷三", ("2019.12", "卷三"): "卷一",
    ("2020.9", "卷一"): "卷三", ("2020.9", "卷三"): "卷一",
}
