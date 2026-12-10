import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ep08_ahmed import *
from ep08_ahmed import TAGS
def e1():
    c = hostel("day"); put(c, "ahmed", 500, 1900, 820, wear="ahmed_casual", pose="hold", mood="wonder"); book(c, 500, 1900 - 5.0 * 82, 82); return c
def e2():
    c = bus_stop(); put(c, "ahmed", 594, 1900, 820, wear="ahmed_kameez", mood="smile", bag=(150, 90, 50)); return c
def e3():
    c = interior("evening"); put(c, "wife", 320, 1860, 720, mood="smile", look=8); put(c, "ahmed", 800, 1890, 820, wear="ahmed_kameez", mood="smile", look=-6); return c
def e4():
    c = hostel("night"); put(c, "friend", 830, 1900, 800, pose="open", look=-8); put(c, "ahmed", 360, 1900, 800, wear="ahmed_casual", mood="sad", look=8); return c
def e5():
    c = courtyard_night(); put(c, "father", 340, 1860, 820, pose="open", look=8); put(c, "ahmed", 820, 1890, 820, wear="ahmed_kameez", mood="smile", look=-6); return c
def e6():
    c = classroom(exam=True); put(c, "ahmed", 594, 1900, 820, wear="ahmed_casual", pose="hold", mood="smile"); paper(c, 594, 1900 - 5.0 * 82, 82); return c
EP = dict(series_ur="احمد کی کہانی", series_en="AHMED'S STORY", slug="ahmed", number=14,
  next_ur="ایک فون... اور احمد باپ بن گیا!", next_en="One phone call... and Ahmed became a father!", follow="Follow for Part 15",
  end_line="اگلی قسط میں دیکھیے، ایک فون، اور احمد کی زندگی کی سب سے بڑی خوشی۔",
  caption="احمد کی کہانی — قسط ۱۴ 📚 \"شوہر بھی، طالب علم بھی!\"\nAhmed ki Kahani — Qist 14: Parhai aur zimmedari ❤️\nAhmed's Story, Episode 14: weekend buses, tight money, ACCA exams, and a wife who says \"keep studying, I am with you.\"\nPart 15: Bete ki paidaish 👇" + TAGS,
  scenes=[
  (e1, 1, [("narrator", "شادی کے بعد احمد لاہور لوٹا، مگر اب وہ اکیلا نہیں تھا۔", None, "After the wedding Ahmed went back to Lahore, but now he was not alone."),
           ("ahmed", "اب کتاب کے ساتھ ساتھ ایک گھر کی فکر بھی ہے!", None, "Now along with my books, I have a home to think about!"),
           ("narrator", "دن میں کلاس، رات کو پڑھائی، اور دل گاؤں میں۔", None, "Classes by day, studying by night, and his heart in the village.")]),
  (e2, -1, [("narrator", "ہر ہفتے لمبا سفر، لاہور سے گاؤں، گاؤں سے لاہور۔", None, "Every week a long journey: Lahore to the village, the village to Lahore."),
            ("ahmed", "بس میں بھی کتاب کھلی رہتی ہے، ایک منٹ بھی ضائع نہیں کرنا!", None, "Even on the bus my book stays open. Not a minute to waste!")]),
  (e3, 1, [("narrator", "گھر پہنچا تو بیوی نے پراٹھے باندھ کر رکھے تھے۔", None, "When he reached home, his wife had parathas packed for him."),
           ("narrator", "اس نے کہا: گھر کی فکر نہ کریں، آپ بس پڑھائی پر دھیان دیں۔", None, "She said: don't worry about the house, just focus on your studies."),
           ("ahmed", "تمہارا ساتھ ہے تو ہر مشکل آسان لگتی ہے۔", None, "With you beside me, every difficulty feels easy.")]),
  (e4, -1, [("friend", "یار، فیس، کرایہ، بس کا خرچ... گزارا کیسے کرو گے؟", "یار، فیس، کرایہ، بس کا خرچ، گزارا کیسے کرو گے؟", "Friend, fees, rent, bus fare... how will you manage?"),
            ("ahmed", "خرچ کم کروں گا، محنت زیادہ۔ باہر کا کھانا بند!", None, "I'll spend less and work harder. No more eating out!"),
            ("friend", "واہ دولہے میاں! تم تو بالکل بدل گئے ہو۔", None, "Wow, groom! You have completely changed.")]),
  (e5, 1, [("father", "بیٹا، تھکنا نہیں۔ جب تک میں زندہ ہوں، تمہاری پڑھائی نہیں رکے گی۔", None, "Son, don't get tired. As long as I live, your studies will not stop."),
           ("ahmed", "ابو، ایک دن یہ ساری قربانیاں رنگ لائیں گی، ان شاء اللہ۔", None, "Abu, one day all these sacrifices will pay off, God willing.")]),
  (e6, 1, [("narrator", "اور پھر امتحان کا دن آیا۔ احمد نے پوری جان لگا دی۔", None, "And then exam day came. Ahmed gave it everything."),
           ("ahmed", "الحمدللہ! پیپر اچھا ہو گیا۔ اب گھر چلتے ہیں!", None, "Thank God! The paper went well. Now let's go home!"),
           ("narrator", "مگر گاؤں میں ایک ایسی خبر انتظار کر رہی تھی، جو اس کی زندگی بدلنے والی تھی۔", None, "But in the village, news was waiting that would change his life.")]),
  ])
