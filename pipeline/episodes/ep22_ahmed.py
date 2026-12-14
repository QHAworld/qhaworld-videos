import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ep08_ahmed import *
from ep08_ahmed import TAGS
def n1():
    c = courtyard_night(); put(c, "father", 300, 1880, 800, mood="wonder", look=8)
    put(c, "mother", 580, 1880, 760, mood="wonder", look=6)
    put(c, "ahmed", 880, 1900, 820, wear="ahmed_casual", pose="open", mood="smile", look=-8); return c
def n2():
    c = interior("night"); lantern(c, 594, 1180)
    put(c, "wife", 360, 1880, 760, mood="smile", look=8)
    put(c, "ahmed", 830, 1900, 820, wear="ahmed_casual", mood="wonder", look=-8); return c
def n3():
    c = office(); put(c, "clerk", 860, 1880, 820, pose="open", mood="smile", look=-8); desk(c)
    u = put(c, "ahmed", 330, 1900, 820, wear="ahmed_casual", pose="hold", mood="smile", look=8); paper(c, 330, 1900 - 5.0 * u, u); return c
def n4():
    c = village_path("dawn"); put(c, "mother", 300, 1880, 760, pose="open", mood="sad", look=8)
    put(c, "kid", 560, 1900, 470, name="son", mood="sad", look=6)
    put(c, "ahmed", 860, 1900, 820, wear="ahmed_casual", mood="sad", look=-8, bag=(150, 90, 50)); return c
def n5():
    c = village_path("dawn"); put(c, "father", 340, 1880, 800, pose="open", mood="smile", look=8)
    put(c, "ahmed", 820, 1900, 820, wear="ahmed_casual", mood="sad", look=-8, bag=(150, 90, 50)); return c
def n6():
    c = airport("night"); put(c, "ahmed", 760, 1900, 820, wear="ahmed_casual", mood="wonder", look=-4, bag=(150, 90, 50)); return c
EP = dict(series_ur="احمد کی کہانی", series_en="AHMED'S STORY", slug="ahmed", number=22,
  next_ur="مکہ اور مدینہ کا سفر... دل کی مراد!", next_en="The journey to Makkah and Madinah!", follow="Follow for Part 23",
  end_line="اگلی قسط میں دیکھیے، احمد کا عمرہ اور مدینہ کی حاضری۔",
  caption="احمد کی کہانی — قسط ۲۲ ✈️ \"ماں کی دعا ساتھ ہو تو ہر سفر آسان ہے!\"\nAhmed ki Kahani — Qist 22: Saudi Arab ka faisla ❤️\nAhmed's Story, Episode 22: after istikhara, Ahmed decides to move to Saudi Arabia, and says goodbye to his family.\nPart 23: Umrah aur Madinah 👇" + TAGS,
  scenes=[
  (n1, 1, [("narrator", "استخارے کے بعد، احمد کا دل مطمئن تھا۔ اگلی صبح اس نے سب کو بتایا۔", None, "After istikhara, Ahmed's heart was at peace. The next morning he told everyone."),
           ("ahmed", "ابو، امی... میں نے سعودی عرب جانے کا فیصلہ کیا ہے۔", "ابو، امی، میں نے سعودی عرب جانے کا فیصلہ کیا ہے۔", "Abu, Ammi... I have decided to go to Saudi Arabia."),
           ("mother", "اتنی دور، میرے بیٹے؟ مگر اگر اللہ نے وہاں رزق لکھا ہے، تو جاؤ۔", None, "So far away, my son? But if Allah has written your provision there, then go."),
           ("father", "بیٹا، ہماری دعائیں ہر قدم پر تمہارے ساتھ ہیں۔", None, "Son, our prayers are with you at every step.")]),
  (n2, -1, [("narrator", "رات کو اس کی بیوی نے بس اتنا کہا: آپ جائیں، گھر اور بچوں کو میں سنبھال لوں گی۔", None, "At night his wife simply said: you go, I will look after the home and the children."),
            ("ahmed", "تمہارے بغیر یہ فیصلہ ممکن ہی نہیں تھا۔ میں جلد تم سب کو بلاؤں گا، ان شاء اللہ۔", None, "Without you this decision was never possible. I will call you all soon, In sha Allah.")]),
  (n3, 1, [("narrator", "پھر شروع ہوئے کاغذات، میڈیکل، اور ویزے کا انتظار۔", None, "Then came the papers, the medical, and the wait for the visa."),
           ("clerk", "احمد صاحب، مبارک ہو! آپ کا ویزا آ گیا ہے۔", None, "Ahmed sahib, congratulations! Your visa has arrived."),
           ("ahmed", "الحمدللہ! اب سفر کی تیاری۔", None, "Alhamdulillah! Now, to prepare for the journey.")]),
  (n4, -1, [("narrator", "روانگی کی صبح، پورا گاؤں جیسے خاموش تھا۔ بیٹا باپ کی ٹانگوں سے لپٹ گیا۔", None, "On the morning he left, the whole village seemed quiet. His son clung to his father's legs."),
            ("mother", "یہ لو، تمہارے لیے پراٹھے بنائے ہیں۔ راستے میں کھا لینا۔", None, "Here, I made parathas for you. Eat them on the way."),
            ("ahmed", "امی، رو مت۔ آپ کی دعا ہی میرا اصل سامان ہے۔", None, "Ammi, don't cry. Your prayer is my real luggage.")]),
  (n5, 1, [("father", "بیٹا، پردیس میں نماز مت چھوڑنا، اور سچ کا ساتھ کبھی نہ چھوڑنا۔", None, "Son, in a foreign land never leave your prayers, and never leave the truth."),
           ("ahmed", "وعدہ ابو۔ آپ کا سر کبھی نیچا نہیں ہونے دوں گا۔", None, "I promise, Abu. I will never let your head bow in shame.")]),
  (n6, 1, [("narrator", "ایئرپورٹ پر، پہلی بار احمد اکیلا تھا۔ جیب میں ٹکٹ، اور دل میں بہت سے خواب۔", None, "At the airport, Ahmed was alone for the first time. A ticket in his pocket, and many dreams in his heart."),
           ("ahmed", "یا اللہ، گھر سے دور جا رہا ہوں۔ تیرے گھر کے قریب پہنچا دے۔", None, "O Allah, I am going far from home. Bring me close to Your House."),
           ("narrator", "اور جہاز نے اڑان بھری... ایک نئی زمین کی طرف۔", "اور جہاز نے اڑان بھری، ایک نئی زمین کی طرف۔", "And the plane took off... towards a new land.")]),
  ])
