import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ep08_ahmed import *
from ep08_ahmed import TAGS, phone_scene
def m1():
    c = textile_mill("day"); put(c, "boss", 830, 1900, 820, pose="open", look=-8)
    put(c, "ahmed", 360, 1900, 820, wear="ahmed_casual", mood="smile", look=8, bag=(150, 90, 50)); return c
def m2():
    c = textile_mill("day"); put(c, "clerk", 830, 1900, 820, mood="wonder", look=-8)
    u = put(c, "ahmed", 360, 1900, 820, wear="ahmed_casual", pose="hold", mood="smile", look=8); paper(c, 360, 1900 - 5.0 * u, u); return c
def m3():
    c = office(); put(c, "boss", 860, 1880, 820, pose="open", mood="smile", look=-8); desk(c); files_stack(c, 1080, 1600, 3)
    put(c, "ahmed", 330, 1900, 820, wear="ahmed_casual", mood="smile", look=8); return c
def m4():
    c = courtyard_night(); put(c, "wife", 380, 1880, 760, mood="smile", look=8)
    put(c, "kid", 590, 1900, 470, name="son", mood="smile", look=6)
    put(c, "ahmed", 840, 1900, 820, wear="ahmed_casual", pose="open", mood="smile", look=-8); return c
def m5():
    c = textile_mill("night"); put(c, "ahmed", 560, 1900, 820, wear="ahmed_casual", mood="wonder"); return c
def m6():
    c = courtyard_night(); put(c, "father", 380, 1880, 800, pose="open", mood="smile", look=8)
    put(c, "ahmed", 820, 1900, 820, wear="ahmed_casual", mood="wonder", look=-8); return c
EP = dict(series_ur="احمد کی کہانی", series_en="AHMED'S STORY", slug="ahmed", number=21,
  next_ur="سعودی عرب کا فیصلہ... گھر والوں سے الوداع!", next_en="The Saudi Arabia decision... goodbye to family!", follow="Follow for Part 22",
  end_line="اگلی قسط میں دیکھیے، احمد کا سب سے بڑا فیصلہ۔",
  caption="احمد کی کہانی — قسط ۲۱ 🧵 \"خواب، تنخواہ سے بڑے ہوتے ہیں!\"\nAhmed ki Kahani — Qist 21: Textile mill ❤️\nAhmed's Story, Episode 21: three years at a textile mill, a steady job and a growing family, but his dreams are getting bigger.\nPart 22: Saudi Arab ka faisla 👇" + TAGS,
  scenes=[
  (m1, 1, [("narrator", "آڈٹ کے بعد، احمد نے ٹیکسٹائل مل میں اکاؤنٹس کی نوکری شروع کی۔", None, "After audit, Ahmed started an accounts job at the textile mill."),
           ("boss", "ہمیں تمہارا آڈٹ والا کام یاد ہے۔ اب یہاں کا حساب تمہارے ہاتھ میں ہے۔", None, "We remember your audit work. Now the accounts here are in your hands."),
           ("ahmed", "سر، اعتماد کا شکریہ۔ میں آپ کو مایوس نہیں کروں گا۔", None, "Sir, thank you for the trust. I won't let you down.")]),
  (m2, -1, [("narrator", "روئی کی گانٹھوں سے کپڑے کے تھانوں تک، احمد ہر چیز کا حساب رکھتا۔", None, "From cotton bales to rolls of cloth, Ahmed kept account of everything."),
            ("ahmed", "اگر بجلی کا خرچ رات کی شفٹ میں کم کریں، تو مل کا بہت پیسہ بچ سکتا ہے۔", None, "If we cut electricity costs on the night shift, the mill can save a lot of money."),
            ("clerk", "احمد صاحب، یہ تو کسی نے سوچا ہی نہیں تھا!", None, "Ahmed sahib, nobody had even thought of that!")]),
  (m3, 1, [("narrator", "سال گزرتے گئے۔ ایک، دو، تین سال۔", None, "The years went by. One, two, three years."),
           ("boss", "احمد، تمہاری محنت سے مل کا نقصان کم ہوا ہے۔ تمہاری تنخواہ بڑھا دی گئی ہے۔", None, "Ahmed, your hard work has cut the mill's losses. Your salary has been raised."),
           ("ahmed", "الحمدللہ! شکریہ سر۔", None, "Alhamdulillah! Thank you, sir.")]),
  (m4, -1, [("narrator", "گھر میں سکون تھا۔ بیوی کا ساتھ، اور بچوں کی ہنسی۔", None, "There was peace at home. His wife's support, and the children's laughter."),
            ("ahmed", "اللہ کا شکر ہے، آج ہمارے پاس سب کچھ ہے۔", None, "Thanks to Allah, today we have everything.")]),
  (m5, 1, [("narrator", "مگر رات کو، مشینوں کی آواز میں، احمد کے دل میں ایک سوال گونجتا۔", None, "But at night, among the sound of the machines, a question echoed in Ahmed's heart."),
           ("ahmed", "کیا میری منزل یہیں ہے؟ یا اللہ نے میرے لیے اس سے بڑا کچھ لکھا ہے؟", None, "Is this my final destination? Or has Allah written something bigger for me?")]),
  (m6, 1, [("ahmed", "ابو، دوست کہتے ہیں سعودی عرب میں اکاؤنٹنٹس کے لیے بہت مواقع ہیں۔", None, "Abu, friends say there are many opportunities for accountants in Saudi Arabia."),
           ("father", "بیٹا، پرندہ بھی رزق کے لیے گھونسلا چھوڑتا ہے۔ استخارہ کرو، پھر فیصلہ کرو۔", None, "Son, even a bird leaves its nest for its provision. Pray istikhara, then decide."),
           ("narrator", "اور اس رات، احمد نے اپنی زندگی کا سب سے بڑا فیصلہ کیا...", "اور اس رات، احمد نے اپنی زندگی کا سب سے بڑا فیصلہ کیا۔", "And that night, Ahmed made the biggest decision of his life...")]),
  ])
