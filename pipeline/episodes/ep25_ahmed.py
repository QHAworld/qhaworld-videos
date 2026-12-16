import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ep08_ahmed import *
from ep08_ahmed import TAGS
def ahmed_phone(mood="smile"):
    c = riyadh("night"); x, y, h = 594, 1900, 830; u = h / 10.; sh = y - h + u * .95 + u * 1.6
    put(c, "ahmed", x, y, h, wear="ahmed_casual", mood=mood, pose=[(-1, (x - 1.8 * u, y - 4.6 * u)), (1, (x + 1.15 * u, sh - 1.2 * u))]); phone_at_ear(c, x, y, h); return c
def f1():
    c = office(); put(c, "boss", 860, 1880, 820, pose="open", mood="smile", look=-8); desk(c); files_stack(c, 1080, 1600, 3)
    put(c, "ahmed", 330, 1900, 820, wear="ahmed_casual", mood="wonder", look=8); return c
def f2():
    c = office(); put(c, "ahmed", 860, 1880, 830, wear="ahmed_casual", pose="hold", mood="smile", look=-6); desk(c)
    files_stack(c, 680, 1600, 5); files_stack(c, 1110, 1600, 6); return c
def f3():
    c = office(); put(c, "boss", 860, 1880, 820, pose="point", mood="smile", look=-8); desk(c)
    put(c, "ahmed", 330, 1900, 830, wear="ahmed_casual", pose="cheer", mood="smile", look=8); return c
def f4(): return ahmed_phone()
def f4b():
    c = courtyard_night(); x, y, h = 594, 1860, 820; u = h / 10.; sh = y - h + u * .95 + u * 1.6
    put(c, "father", x, y, h, mood="smile", pose=[(-1, (x - 1.8 * u, y - 4.6 * u)), (1, (x + 1.15 * u, sh - 1.2 * u))]); phone_at_ear(c, x, y, h); return c
def f5():
    c = airport("day")
    put(c, "father", 150, 1900, 800, mood="smile", look=8)
    put(c, "mother", 370, 1900, 740, pose="hold", mood="smile", look=8)
    put(c, "ahmed", 640, 1900, 830, wear="ahmed_casual", pose="open", mood="smile", look=-8)
    put(c, "wife", 1010, 1900, 740, mood="smile", look=-8)
    put(c, "kid", 830, 1900, 440, name="son", pose="cheer", mood="smile", look=-8)
    put(c, "kid", 1120, 1900, 370, wear="daughter", name="daughter", mood="smile", look=-10); return c
def f6():
    c = mosque_night()
    put(c, "father", 330, 1920, 810, wear="father_ihram", pose="cheer", mood="sad", look=8)
    put(c, "mother", 594, 1920, 740, wear="mother_umrah", pose="hold", mood="smile", look=-4)
    put(c, "ahmed", 860, 1920, 840, wear="ahmed_ihram", pose="hold", mood="smile", look=-8); return c
def f7():
    c = courtyard_night()
    put(c, "father", 200, 1880, 790, mood="smile", look=8)
    put(c, "mother", 400, 1880, 730, mood="smile", look=8)
    put(c, "ahmed", 660, 1880, 830, wear="ahmed_kameez", pose="open", mood="smile")
    put(c, "wife", 900, 1880, 730, mood="smile", look=-8)
    put(c, "kid", 1070, 1880, 450, name="son", pose="wave", mood="smile", look=-8)
    put(c, "kid", 520, 1880, 390, wear="daughter", name="daughter", pose="cheer", mood="smile"); return c
EP = dict(series_ur="احمد کی کہانی", series_en="AHMED'S STORY", slug="ahmed", number=25,
  next_ur="نئی کہانی: دو دوست، ایک گاؤں!", next_en="New series: Two Friends, one village!", follow="Follow for the new series",
  end_line="احمد کی کہانی یہاں ختم ہوئی۔ جلد آ رہی ہے نئی کہانی، دو دوست۔",
  caption="احمد کی کہانی — قسط ۲۵ (آخری قسط) 🕋 \"الحمدللہ... آج ہم خوش ہیں!\"\nAhmed ki Kahani — Qist 25 (Finale): Alhamdulillah ❤️\nAhmed's Story, Final Episode: hired as financial analyst, promoted to manager, and his parents come for Umrah. Never give up!\nNew series coming soon: Do Dost (Two Friends) 👇" + TAGS,
  scenes=[
  (f1, 1, [("narrator", "سات مہینے پورے ہوئے، تو مینیجر صاحب نے احمد کو اپنے کمرے میں بلایا۔", None, "When the seven months were over, the manager called Ahmed to his office."),
           ("boss", "احمد، اب کنسلٹنٹ نہیں۔ ہم تمہیں فنانشل اینالسٹ کی مستقل نوکری دے رہے ہیں۔", "احمد، اب کنسلٹنٹ نہیں۔ ہم تمہیں فنانشل اینالسٹ کی مستقل نوکری دے رہے ہیں۔", "Ahmed, no more consultant. We are offering you a permanent job as a financial analyst."),
           ("ahmed", "الحمدللہ! سر، یقین نہیں آ رہا۔ آپ کا بھروسہ کبھی نہیں توڑوں گا۔", None, "Alhamdulillah! Sir, I can't believe it. I will never break your trust.")]),
  (f2, -1, [("narrator", "نئی کرسی، نئی ذمہ داری، مگر احمد وہی تھا۔ سب سے پہلے آتا، سب کے بعد جاتا۔", None, "A new chair, new responsibility, but Ahmed was the same. First to arrive, last to leave."),
            ("ahmed", "ابو کہتے تھے، محنت کبھی ضائع نہیں ہوتی۔ آج سمجھ آ رہی ہے۔", None, "Abu used to say hard work is never wasted. Today I understand.")]),
  (f3, 1, [("narrator", "ٹھیک ایک سال بعد...", "ٹھیک ایک سال بعد۔", "Exactly one year later..."),
           ("boss", "مبارک ہو احمد! آج سے تم اس ڈیپارٹمنٹ کے مینیجر ہو۔", None, "Congratulations Ahmed! From today, you are the manager of this department."),
           ("ahmed", "سر، یہ میری نہیں، میرے امی ابو کی دعاؤں کی کامیابی ہے۔", None, "Sir, this is not my success, it is the success of my parents' prayers.")]),
  (f4, -1, [("narrator", "اسی رات اس نے گاؤں فون کیا۔", None, "That same night he called the village."),
            ("ahmed", "ابو! میں مینیجر بن گیا ہوں۔ اور اب میں آپ کو اور امی کو عمرے پر بلا رہا ہوں۔", None, "Abu! I've become a manager. And now I'm inviting you and Ammi for Umrah.")]),
  (f4b, 1, [("father", "بیٹا... تم نے آج ہمارا سب سے بڑا خواب پورا کر دیا۔", "بیٹا، تم نے آج ہمارا سب سے بڑا خواب پورا کر دیا۔", "Son... today you have fulfilled our biggest dream.")]),
  (f5, 1, [("narrator", "اور پھر وہ دن آیا۔ امی، ابو، بیوی اور بچے، سب ایئرپورٹ سے باہر آئے۔", None, "And then that day came. Ammi, Abu, his wife and children, all came out of the airport."),
           ("mother", "میرا بیٹا! گاؤں کی گلیوں سے یہاں تک... اللہ تیرا شکر ہے۔", "میرا بیٹا! گاؤں کی گلیوں سے یہاں تک۔ اللہ تیرا شکر ہے۔", "My son! From the village lanes to here... thank You, Allah.")]),
  (f6, -1, [("narrator", "سفید احرام میں، تینوں ایک ساتھ اللہ کے گھر کے سامنے کھڑے تھے۔", None, "In white ihram, the three of them stood together before the House of Allah."),
            ("ahmed", "یا اللہ، یہیں کھڑے ہو کر دعا مانگی تھی۔ تو نے سن لی۔", None, "O Allah, I stood right here and made this dua. You heard it."),
            ("father", "بیٹا، اللہ تمہیں ہمیشہ کامیاب رکھے۔", None, "Son, may Allah always keep you successful.")]),
  (f7, 1, [("ahmed", "دوستو، میری کہانی بس اتنی ہے۔ ہمت مت ہارو، والدین کی دعا لو، اور محنت کرتے رہو۔", None, "Friends, that is my whole story. Don't lose hope, take your parents' prayers, and keep working hard."),
           ("narrator", "گاؤں کا ایک عام لڑکا، آج ایک خوش گھرانے کا سربراہ ہے۔ اور آج... ہم خوش ہیں۔ الحمدللہ۔", "گاؤں کا ایک عام لڑکا، آج ایک خوش گھرانے کا سربراہ ہے۔ اور آج، ہم خوش ہیں۔ الحمدللہ۔", "An ordinary village boy now heads a happy family. And today... we are happy. Alhamdulillah.")]),
  ])
