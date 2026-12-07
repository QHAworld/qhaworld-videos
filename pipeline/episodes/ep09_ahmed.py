import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ep08_ahmed import *
from ep08_ahmed import TAGS, phone_scene
def t1():
    c = brick_school(gov=True); put(c, "ahmed", 360, 1900, 780, wear="ahmed_uniform", mood="sad", look=8, bag=(150, 90, 50)); put(c, "friend", 830, 1900, 800, pose="open", look=-8); return c
def t2():
    c = classroom(); put(c, "teacher", 300, 1800, 820, pose="point", look=8, name="master"); put(c, "ahmed", 850, 1850, 740, wear="ahmed_uniform", mood="sad", look=-8)
    kids_backs(c, [(200, 2060), (560, 2080), (940, 2070)]); return c
def t3():
    c = hostel("evening"); put(c, "ahmed", 500, 1900, 820, wear="ahmed_casual", mood="sad", pose="hold"); u = 82; paper(c, 500, 1900 - 5.0 * u, u); return c
def t4(): return phone_scene(mood="sad")
def t5():
    c = hostel("night"); put(c, "friend", 850, 1900, 780, pose="open", look=-8); put(c, "ahmed", 360, 1900, 780, wear="ahmed_casual", pose="hold"); book(c, 360, 1900 - 5.0 * 78, 78); return c
def t6():
    c = classroom(); put(c, "teacher", 250, 1800, 800, pose="cheer", look=8, name="master"); put(c, "ahmed", 610, 1850, 760, wear="ahmed_uniform", pose="cheer"); put(c, "friend", 960, 1860, 740, look=-8, pose="open"); return c
EP = dict(series_ur="احمد کی کہانی", series_en="AHMED'S STORY", slug="ahmed", number=9,
  next_ur="۲۰۱۴... ایف ایس سی کے بعد احمد کیا کرے گا؟", next_en="2014... what will Ahmed do after FSc?", follow="Follow for Part 10",
  end_line="اگلی قسط میں دیکھیے، ایف ایس سی کے بعد، احمد کیا کرے گا؟",
  caption="احمد کی کہانی — قسط ۹ 📚 \"بیج بو کر اگلے دن فصل نہیں ملتی!\"\nAhmed ki Kahani — Qist 9: FSc ki mehnat ❤️\nAhmed's Story, Episode 9: last in the first test, and a father's words that changed everything.\nPart 10: 2014 — aage kya? 👇" + TAGS,
  scenes=[
  (t1, 1, [("narrator", "کالج کا پہلا دن... سب لڑکے احمد سے آگے لگ رہے تھے۔", "کالج کا پہلا دن۔ سب لڑکے احمد سے آگے لگ رہے تھے۔", "First day of college... every boy seemed ahead of Ahmed."),
           ("friend", "گاؤں کے اسکول سے آئے ہو؟ یار، یہاں پڑھائی بہت مشکل ہے۔", None, "From a village school? Friend, studies here are very hard."),
           ("ahmed", "مشکل ہے، ناممکن تو نہیں!", None, "It's hard, but it's not impossible!")]),
  (t2, -1, [("master", "احمد! اس سوال کا جواب دو۔", None, "Ahmed! Answer this question."),
            ("ahmed", "سر، معاف کیجیے، مجھے سمجھ نہیں آیا۔", None, "Sorry, sir, I didn't understand it."),
            ("narrator", "کلاس میں خاموشی چھا گئی، اور احمد کا سر جھک گیا۔", None, "The class went silent, and Ahmed lowered his head.")]),
  (t3, 1, [("narrator", "پہلے ٹیسٹ میں، احمد کے نمبر سب سے کم تھے۔", None, "In the first test, Ahmed's marks were the lowest."),
           ("ahmed", "شاید میں غلط جگہ آ گیا ہوں۔", None, "Maybe I have come to the wrong place."),
           ("narrator", "ساری رات وہ یہی سوچتا رہا۔ واپس چلا جاؤں، یا رک جاؤں؟", None, "All night he kept thinking: should I go back, or stay?")]),
  (t4, -1, [("father", "بیٹا، بیج بو کر اگلے دن فصل نہیں ملتی۔ صبر کرو، اور محنت کرو۔", None, "Son, you don't get a harvest the day after sowing. Be patient and work hard."),
            ("ahmed", "جی ابو، میں ہار نہیں مانوں گا۔", None, "Yes, Abu. I won't give up."),
            ("father", "تم بس محنت نہ چھوڑنا، باقی اللہ پر چھوڑ دو۔", None, "Just don't stop working hard. Leave the rest to Allah.")]),
  (t5, 1, [("friend", "رات کے دو بج گئے ہیں، اب تو سو جاؤ!", None, "It's two in the morning, go to sleep!"),
           ("ahmed", "بس، ایک سوال اور۔", None, "Just one more question."),
           ("narrator", "ایک سوال، پھر ایک اور... مہینوں یہی چلتا رہا۔", "ایک سوال، پھر ایک اور۔ مہینوں یہی چلتا رہا۔", "One question, then another... it went on for months.")]),
  (t6, 1, [("master", "شاباش! اس بار سب سے اچھا ٹیسٹ احمد کا ہے!", None, "Well done! This time the best test is Ahmed's!"),
           ("friend", "یار احمد، مجھے بھی پڑھا دو!", None, "Ahmed, my friend, teach me too!"),
           ("ahmed", "کیوں نہیں؟ آؤ، مل کر پڑھتے ہیں۔", None, "Why not? Come, let's study together."),
           ("narrator", "جو لڑکا سب سے پیچھے تھا، آج سب سے آگے تھا۔", None, "The boy who was last of all was now ahead of everyone.")]),
  ])
