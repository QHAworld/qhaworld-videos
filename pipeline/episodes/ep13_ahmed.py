import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ep08_ahmed import *
from ep08_ahmed import TAGS
def d1():
    c = village_path("evening"); put(c, "ahmed", 594, 1900, 820, wear="ahmed_kameez", mood="smile", bag=(150, 90, 50)); return c
def d2():
    c = interior("evening"); put(c, "mother", 300, 1840, 740, pose="open", look=8); put(c, "ahmed", 820, 1890, 800, wear="ahmed_kameez", mood="smile", look=-6); return c
def d3():
    c = wedding_courtyard(); put(c, "friend", 260, 1900, 780, pose="cheer", look=8); put(c, "ahmed", 640, 1900, 820, wear="groom", mood="smile", look=-4); put(c, "father", 1000, 1860, 820, pose="open", look=-8); return c
def d4():
    c = wedding_courtyard(); put(c, "ahmed", 420, 1880, 820, wear="groom", mood="smile", look=8); put(c, "bride", 760, 1860, 720, mood="smile", look=-6); return c
def d5():
    c = wedding_courtyard(); put(c, "mother", 250, 1840, 740, pose="open", look=8); put(c, "ahmed", 594, 1890, 820, wear="groom", look=0, pose="hold"); put(c, "father", 960, 1850, 820, pose="open", look=-8); return c
def d6():
    c = interior("night"); lantern(c, 594, 1180); put(c, "ahmed", 594, 1890, 820, wear="ahmed_kameez", pose="hold"); book(c, 594, 1890 - 5.0 * 82, 82); return c
EP = dict(series_ur="احمد کی کہانی", series_en="AHMED'S STORY", slug="ahmed", number=13,
  next_ur="شوہر بھی، طالب علم بھی... کیا احمد دونوں نبھا پائے گا؟", next_en="Husband and student. Can he do both?", follow="Follow for Part 14",
  end_line="اگلی قسط میں دیکھیے، شوہر بھی اور طالب علم بھی، کیا احمد دونوں ذمہ داریاں نبھا پائے گا؟",
  caption="احمد کی کہانی — قسط ۱۳ 💍 \"سادگی میں ہی برکت ہے!\"\nAhmed ki Kahani — Qist 13: Shaadi ❤️\nAhmed's Story, Episode 13: a simple village wedding, a good life partner, and his parents' duas.\nPart 14: Parhai aur zimmedari 👇" + TAGS,
  scenes=[
  (d1, 1, [("narrator", "احمد لاہور سے گاؤں لوٹا، مگر اس بار سفر کچھ اور تھا۔", None, "Ahmed came back from Lahore to the village, but this trip was different."),
           ("ahmed", "وہی گلیاں، وہی درخت... مگر آج دل زور زور سے دھڑک رہا ہے!", "وہی گلیاں، وہی درخت، مگر آج دل زور زور سے دھڑک رہا ہے!", "Same streets, same trees... but today my heart is racing!"),
           ("narrator", "گاؤں والے دروازوں پر کھڑے مسکرا رہے تھے۔", None, "The villagers stood at their doors, smiling.")]),
  (d2, -1, [("mother", "بیٹا، شادی سادہ ہو گی۔ نہ قرض، نہ دکھاوا۔", None, "Son, the wedding will be simple. No loans, no showing off."),
            ("ahmed", "امی، یہی تو میں چاہتا تھا۔ سادگی میں ہی برکت ہے۔", None, "Ammi, that's exactly what I wanted. There is blessing in simplicity.")]),
  (d3, 1, [("friend", "دولہے میاں، آج تو تم شہزادے لگ رہے ہو!", None, "Groom, today you look like a prince!"),
           ("father", "سارا گاؤں آج ہماری خوشی میں شامل ہے۔", None, "The whole village shares our joy today."),
           ("narrator", "ڈھولک کی تھاپ، گیت، اور ہر طرف ہنسی۔", None, "The beat of the dholak, songs, and laughter everywhere.")]),
  (d4, -1, [("narrator", "نکاح ہوا، اور احمد کی زندگی میں ایک نیک ہم سفر آ گئی۔", None, "The nikah was done, and a good life partner came into Ahmed's life."),
            ("ahmed", "اللہ کا شکر ہے۔ مل کر ہر مشکل آسان کریں گے۔", None, "Thanks to Allah. Together we will make every difficulty easy."),
            ("narrator", "دلہن نے بس اتنا کہا: آپ پڑھائی جاری رکھیں، میں ساتھ ہوں۔", None, "The bride only said: keep studying, I am with you.")]),
  (d5, 1, [("mother", "اللہ تم دونوں کو ہمیشہ خوش رکھے۔", None, "May Allah keep you both happy forever."),
           ("father", "بیٹا، اب تم ایک گھر کے ذمہ دار ہو۔ ہمت مت ہارنا۔", None, "Son, now you are responsible for a home. Never lose courage."),
           ("ahmed", "ابو، آپ کی دعائیں ساتھ ہیں تو کوئی ڈر نہیں۔", None, "Abu, with your prayers with me, I have no fear.")]),
  (d6, 1, [("narrator", "مگر چند دن بعد، لاہور کی کتابیں پھر بلا رہی تھیں۔", None, "But a few days later, the books in Lahore were calling again."),
           ("ahmed", "پیپر قریب ہیں، اور اب گھر کی ذمہ داری بھی!", None, "Exams are near, and now a home to look after too!"),
           ("narrator", "شوہر بھی، طالب علم بھی... اصل امتحان تو اب شروع ہوا تھا۔", "شوہر بھی، طالب علم بھی، اصل امتحان تو اب شروع ہوا تھا۔", "Husband and student... the real test had only just begun.")]),
  ])
