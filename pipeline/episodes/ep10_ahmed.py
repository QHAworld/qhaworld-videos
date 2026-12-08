import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ep08_ahmed import *
from ep08_ahmed import TAGS
def a1():
    c = classroom(exam=True); put(c, "ahmed", 690, 1860, 780, wear="ahmed_uniform", pose="hold"); paper(c, 690, 1860 - 5.0 * 78, 78); return c
def a2():
    c = brick_school(gov=True); put(c, "ahmed", 360, 1900, 800, wear="ahmed_uniform", mood="sad", look=8); put(c, "friend", 830, 1900, 800, pose="cheer", look=-8); return c
def a3():
    c = interior("evening"); put(c, "mother", 230, 1840, 740, pose="open", look=8); put(c, "ahmed", 600, 1890, 800, wear="ahmed_kameez", mood="sad"); put(c, "father", 960, 1850, 820, look=-8); return c
def a4():
    c = hostel("night"); put(c, "ahmed", 500, 1900, 820, wear="ahmed_casual", mood="sad", pose="hold"); paper(c, 500, 1900 - 5.0 * 82, 82); return c
def a5():
    c = classroom(); put(c, "teacher", 320, 1860, 840, pose="open", look=8, name="master"); put(c, "ahmed", 840, 1880, 800, wear="ahmed_casual", mood="wonder", look=-8); return c
def a6():
    c = lahore(); put(c, "ahmed", 594, 1900, 820, wear="ahmed_casual", pose="cheer"); return c
EP = dict(series_ur="احمد کی کہانی", series_en="AHMED'S STORY", slug="ahmed", number=10,
  next_ur="اتنی زیادہ فیس... کیا احمد داخلہ لے پائے گا؟", next_en="Such a big fee... can Ahmed get admission?", follow="Follow for Part 11",
  end_line="اگلی قسط میں دیکھیے، کیا احمد، اے سی سی اے میں داخلہ لے پائے گا؟",
  caption="احمد کی کہانی — قسط ۱۰ 🤔 \"سب کے پاس جواب تھا، بس احمد کے پاس نہیں!\"\nAhmed ki Kahani — Qist 10: 2014, aage kya? ❤️\nAhmed's Story, Episode 10: college is over, the future is blank, and one teacher shows him a new road.\nPart 11: ACCA ka faisla 👇" + TAGS,
  scenes=[
  (a1, 1, [("narrator", "۲۰۱۴... پرچے ختم ہو گئے، مگر سب سے مشکل سوال ابھی باقی تھا۔", "دو ہزار چودہ۔ پرچے ختم ہو گئے، مگر سب سے مشکل سوال ابھی باقی تھا۔", "2014... the exams were over, but the hardest question was still left."),
           ("ahmed", "ایف ایس سی تو ہو گئی۔ اب آگے کیا؟", None, "FSc is done. Now what?")]),
  (a2, -1, [("friend", "میں تو انجینئر بنوں گا! اور تم، احمد؟", None, "I'm going to be an engineer! And you, Ahmed?"),
            ("ahmed", "پتا نہیں یار، مجھے ابھی کچھ سمجھ نہیں آ رہا۔", None, "I don't know, friend. Nothing is clear to me yet."),
            ("narrator", "سب کے پاس جواب تھا، بس احمد کے پاس نہیں تھا۔", None, "Everyone had an answer. Only Ahmed didn't.")]),
  (a3, 1, [("mother", "بیٹا، لوگ پوچھتے ہیں، احمد اب کیا بنے گا؟", None, "Son, people ask: what will Ahmed become now?"),
           ("father", "لوگوں کو چھوڑو۔ بیٹا، جو بھی کرو، دل سے کرنا۔", None, "Forget people. Son, whatever you do, do it with your heart."),
           ("ahmed", "جی ابو، بس مجھے راستہ نظر نہیں آ رہا۔", None, "Yes, Abu. I just can't see the way.")]),
  (a4, -1, [("narrator", "رات بھر وہ کاغذ پر راستے لکھتا، اور پھر کاٹ دیتا۔", None, "All night he wrote down paths on paper, then crossed them out."),
            ("ahmed", "یا اللہ، مجھے صحیح راستہ دکھا دے۔", None, "Ya Allah, show me the right path.")]),
  (a5, 1, [("master", "احمد، تم محنتی لڑکے ہو۔ کبھی اے سی سی اے کا نام سنا ہے؟", None, "Ahmed, you're a hard-working boy. Have you ever heard of ACCA?"),
           ("ahmed", "اے سی سی اے؟ سر، یہ کیا ہوتا ہے؟", None, "ACCA? Sir, what is that?"),
           ("master", "یہ اکاؤنٹنگ کی تعلیم ہے، جو دنیا کے بہت سے ملکوں میں مانی جاتی ہے۔", None, "It's an accounting qualification, recognised in many countries of the world."),
           ("master", "مشکل ہے، مگر جو ڈٹ جائے، اس کے لیے دنیا کھل جاتی ہے۔", None, "It's hard, but for those who stand firm, the world opens up.")]),
  (a6, 1, [("narrator", "اس دن پہلی بار، احمد کو اپنا راستہ نظر آیا۔", None, "That day, for the first time, Ahmed saw his path."),
           ("ahmed", "بس! اب میں اے سی سی اے ہی کروں گا!", None, "That's it! I'm going to do ACCA!"),
           ("narrator", "لیکن راستے میں ایک بڑی دیوار کھڑی تھی... فیس!", "لیکن راستے میں، ایک بڑی دیوار کھڑی تھی۔ فیس!", "But a big wall stood in the way... the fee!")]),
  ])
