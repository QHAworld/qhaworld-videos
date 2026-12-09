import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ep08_ahmed import *
from ep08_ahmed import TAGS, phone_scene
def mom_phone(mood="smile"):
    c = interior("day"); x, y, h = 594, 1860, 760; u = h / 10.; sh = y - h + u * .95 + u * 1.6
    put(c, "mother", x, y, h, mood=mood, pose=[(-1, (x - 1.8 * u, y - 4.6 * u)), (1, (x + 1.15 * u, sh - 1.2 * u))]); phone_at_ear(c, x, y, h); return c
def c1():
    c = hostel("day"); put(c, "ahmed", 500, 1900, 820, wear="ahmed_casual", pose="hold"); book(c, 500, 1900 - 5.0 * 82, 82); return c
def c2(): return mom_phone()
def c3(): return phone_scene(mood="wonder")
def c4():
    c = hostel("evening"); put(c, "friend", 830, 1900, 800, pose="cheer", look=-8); put(c, "ahmed", 360, 1900, 800, wear="ahmed_casual", mood="sad", look=8); return c
def c5():
    c = interior("evening"); put(c, "mother", 230, 1840, 740, pose="open", look=8); put(c, "ahmed", 600, 1890, 800, wear="ahmed_kameez", mood="wonder", look=6); put(c, "father", 960, 1850, 820, look=-8); return c
def c6():
    c = courtyard_night(); put(c, "ahmed", 594, 1900, 820, wear="ahmed_kameez", mood="smile"); return c
EP = dict(series_ur="احمد کی کہانی", series_en="AHMED'S STORY", slug="ahmed", number=12,
  next_ur="گاؤں میں شادی کی تیاری... دلہن کون ہے؟", next_en="A village wedding... who is the bride?", follow="Follow for Part 13",
  end_line="اگلی قسط میں دیکھیے، احمد کی سادہ سی شادی، اور ایک نیا سفر۔",
  caption="احمد کی کہانی — قسط ۱۲ 📞 \"بیٹا، میں نے تمہاری شادی کی تاریخ رکھ دی ہے!\"\nAhmed ki Kahani — Qist 12: Maa ka phone ❤️\nAhmed's Story, Episode 12: three months into ACCA, one phone call from Ammi changes everything.\nPart 13: Shaadi 👇" + TAGS,
  scenes=[
  (c1, 1, [("narrator", "اے سی سی اے کو تین مہینے ہوئے تھے، کہ ایک دن فون بجا۔", None, "Three months into ACCA, one day the phone rang."),
           ("ahmed", "امی کا فون؟ اس وقت؟ خیر تو ہے؟", None, "Ammi calling? At this time? Is everything okay?")]),
  (c2, -1, [("mother", "بیٹا، ایک خوشخبری ہے۔ دل تھام کے سننا!", None, "Son, I have good news. Hold your heart and listen!"),
            ("mother", "میں نے تمہاری شادی کی تاریخ رکھ دی ہے!", None, "I have fixed the date of your wedding!")]),
  (c3, 1, [("ahmed", "شادی؟ امی! میں تو ابھی پڑھ رہا ہوں!", None, "Wedding? Ammi! I'm still studying!"),
           ("mother", "پڑھائی بھی ہوتی رہے گی، بیٹا۔ لڑکی بہت نیک ہے، نماز روزے کی پابند۔", None, "Studies will continue, son. The girl is very good, she prays and fasts."),
           ("ahmed", "امی، مجھے سوچنے کا تھوڑا وقت تو دیں۔", None, "Ammi, at least give me a little time to think.")]),
  (c4, -1, [("friend", "کیا ہوا؟ رنگ کیوں اڑا ہوا ہے؟", None, "What happened? Why have you gone pale?"),
            ("ahmed", "یار، امی نے میری شادی کی تاریخ رکھ دی ہے!", None, "Friend, Ammi has fixed my wedding date!"),
            ("friend", "مبارک ہو دولہے میاں! ماں کا فیصلہ دعا ہوتا ہے۔", None, "Congratulations, groom! A mother's decision is a prayer.")]),
  (c5, 1, [("father", "بیٹا، تمہاری ماں نے بہت سوچ کر فیصلہ کیا ہے۔", None, "Son, your mother made this decision after much thought."),
           ("father", "ذمہ داری بڑھے گی، مگر برکت بھی بڑھے گی۔", None, "Responsibility will grow, but so will blessings."),
           ("ahmed", "ابو، آپ دونوں کی خوشی میں ہی میری خوشی ہے۔", None, "Abu, my happiness is in the happiness of you both."),
           ("mother", "جیتے رہو بیٹا! اللہ تمہیں ہمیشہ خوش رکھے۔", None, "Live long, son! May Allah always keep you happy.")]),
  (c6, 1, [("narrator", "اس رات احمد دیر تک تاروں کو دیکھتا رہا۔", None, "That night Ahmed looked at the stars for a long time."),
           ("ahmed", "یا اللہ، پڑھائی بھی اور گھر بھی... مجھے ہمت دینا۔", "یا اللہ، پڑھائی بھی اور گھر بھی، مجھے ہمت دینا۔", "Ya Allah, studies and a home too... give me strength."),
           ("narrator", "گاؤں میں ڈھولک بجنے لگی تھی... شادی کی تیاری شروع ہو چکی تھی۔", "گاؤں میں ڈھولک بجنے لگی تھی، شادی کی تیاری شروع ہو چکی تھی۔", "In the village the dholak had started... wedding preparations had begun.")]),
  ])
