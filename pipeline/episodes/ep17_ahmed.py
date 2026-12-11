import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ep08_ahmed import *
from ep08_ahmed import TAGS, phone_scene
def h1():
    c = classroom(exam=True); put(c, "ahmed", 594, 1900, 820, wear="ahmed_casual", pose="hold", mood="wonder"); paper(c, 594, 1900 - 5.0 * 82, 82); return c
def h2():
    c = hostel("evening"); put(c, "friend", 830, 1900, 800, pose="open", look=-8); put(c, "ahmed", 360, 1900, 820, wear="ahmed_casual", mood="smile", look=8); return c
def h3():
    c = hostel("day"); put(c, "ahmed", 594, 1900, 820, wear="ahmed_casual", pose="cheer", mood="smile"); return c
def h4(): return phone_scene(mood="smile")
def h5():
    c = interior("day"); put(c, "father", 230, 1860, 800, pose="open", mood="smile", look=8)
    put(c, "mother", 600, 1850, 740, mood="smile", look=6)
    put(c, "ahmed", 950, 1890, 820, wear="ahmed_kameez", mood="smile", look=-8); return c
def h6():
    c = interior("evening"); put(c, "wife", 300, 1860, 720, mood="smile", look=8)
    put(c, "kid", 560, 1890, 450, name="son", mood="smile", look=8)
    put(c, "ahmed", 860, 1890, 820, wear="ahmed_kameez", pose="open", mood="smile", look=-6); return c
EP = dict(series_ur="احمد کی کہانی", series_en="AHMED'S STORY", slug="ahmed", number=17,
  next_ur="پہلی نوکری... ایک کنسٹرکشن کمپنی میں!", next_en="First job... at a construction company!", follow="Follow for Part 18",
  end_line="اگلی قسط میں دیکھیے، احمد کی پہلی انٹرنشپ، ایک کنسٹرکشن کمپنی میں۔",
  caption="احمد کی کہانی — قسط ۱۷ 🎓 \"امی، آپ کا بیٹا پاس ہو گیا!\"\nAhmed ki Kahani — Qist 17: ACCA mukammal ❤️\nAhmed's Story, Episode 17: the last paper, the longest wait, and the day the village boy finished ACCA.\nPart 18: Pehli internship 👇" + TAGS,
  scenes=[
  (h1, 1, [("narrator", "آخری پیپر کا دن۔ احمد سب کی دعائیں ساتھ لے کر آیا تھا۔", None, "The day of the final paper. Ahmed had brought everyone's prayers with him."),
           ("ahmed", "بسم اللہ... آج برسوں کی محنت کا امتحان ہے۔", "بسم اللہ، آج برسوں کی محنت کا امتحان ہے۔", "Bismillah... today is the test of years of hard work."),
           ("narrator", "تین گھنٹے... اور قلم ایک لمحے کو نہیں رکا۔", "تین گھنٹے، اور قلم ایک لمحے کو نہیں رکا۔", "Three hours... and his pen did not stop for a moment.")]),
  (h2, -1, [("friend", "یار، پیپر کیسا ہوا؟ چہرہ تو مطمئن لگ رہا ہے!", None, "So, how was the paper? Your face looks calm!"),
            ("ahmed", "اپنی پوری کوشش کی ہے، باقی اللہ کے حوالے۔", None, "I gave it my best. The rest is in Allah's hands."),
            ("friend", "اب رزلٹ تک تو نیند نہیں آئے گی!", None, "Now there'll be no sleep until the result!")]),
  (h3, 1, [("narrator", "پھر وہ دن آیا... رزلٹ کا دن۔ احمد کے ہاتھ کانپ رہے تھے۔", "پھر وہ دن آیا، رزلٹ کا دن۔ احمد کے ہاتھ کانپ رہے تھے۔", "Then that day came... result day. Ahmed's hands were shaking."),
           ("ahmed", "پاس! میں پاس ہو گیا! اے سی سی اے مکمل!", None, "Passed! I passed! ACCA complete!"),
           ("narrator", "اس نے وہیں سجدہ کیا، اور شکر ادا کیا۔", None, "He bowed down right there in prostration and gave thanks.")]),
  (h4, -1, [("ahmed", "امی! آپ کے بیٹے نے اے سی سی اے مکمل کر لیا!", None, "Ammi! Your son has completed ACCA!"),
            ("mother", "الحمدللہ! میری ساری دعائیں قبول ہو گئیں، میرے لال!", None, "Alhamdulillah! All my prayers have been answered, my dear!")]),
  (h5, 1, [("father", "گاؤں کا وہ بچہ، جو لالٹین میں پڑھتا تھا، آج اکاؤنٹنٹ بن گیا!", None, "That village boy who studied by lantern light is an accountant today!"),
           ("mother", "سارے گاؤں میں مٹھائی بانٹو!", None, "Hand out sweets to the whole village!"),
           ("ahmed", "یہ سب آپ کی دعاؤں اور قربانیوں کا پھل ہے۔", None, "All of this is the fruit of your prayers and sacrifices.")]),
  (h6, 1, [("narrator", "بیوی مسکرائی: آپ کی محنت رنگ لائی، اب نئی زندگی شروع کریں۔", None, "His wife smiled: your hard work paid off, now let's start a new life."),
           ("ahmed", "اب نوکری ڈھونڈنی ہے، اپنے بچوں کا مستقبل بنانا ہے۔", None, "Now I must find a job and build my children's future."),
           ("narrator", "مگر عملی دنیا... کتابوں سے بہت مختلف تھی۔", "مگر عملی دنیا، کتابوں سے بہت مختلف تھی۔", "But the real world... was very different from books.")]),
  ])
