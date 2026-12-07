import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scenes import *
import renderd
# Ahmed is a college student now: a young man's voice from here on
renderd.VOICES["ahmed"] = ("fasih", 1.0, 1.12)
renderd.VOICES["friend"] = ("fasih", 0.96, 1.27)
TAGS = "\n\n#ahmedkikahani #reallifestory #urdu #urdustory #pakistan #motivation #QHAWorld #fyp #foryou"
def s1():
    c = lahore(); put(c, "ahmed", 594, 1900, 800, wear="ahmed_kameez", pose="open", mood="smile", bag=(150, 90, 50)); return c
def s2():
    c = lahore(); put(c, "ahmed", 360, 1900, 780, wear="ahmed_kameez", mood="smile", look=8, bag=(150, 90, 50))
    put(c, "friend", 830, 1900, 800, pose="point", look=-8); return c
def s3():
    c = hostel("day"); put(c, "ahmed", 470, 1900, 800, wear="ahmed_kameez", mood="smile", look=6, bag=(150, 90, 50)); return c
def s4():
    c = hostel("evening"); put(c, "friend", 830, 1900, 800, pose="hold", look=-8); put(c, "ahmed", 360, 1900, 780, wear="ahmed_casual", mood="sad", look=8); return c
def phone_scene(a="ahmed", mood="smile", wear="ahmed_casual"):
    c = hostel("night"); x, y, h = 520, 1900, 820; u = h / 10.; sh = y - h + u * .95 + u * 1.6
    put(c, "ahmed", x, y, h, wear=wear, mood=mood, pose=[(-1, (x - 1.8 * u, y - 4.6 * u)), (1, (x + 1.15 * u, sh - 1.2 * u))]); phone_at_ear(c, x, y, h); return c
def s5(): return phone_scene()
def s6():
    c = hostel("night"); put(c, "ahmed", 500, 1900, 820, wear="ahmed_casual", mood="sad", pose="hold"); return c
EP = dict(series_ur="احمد کی کہانی", series_en="AHMED'S STORY", slug="ahmed", number=8,
  next_ur="کیا گاؤں کا لڑکا شہر والوں کا مقابلہ کر پائے گا؟", next_en="Can he compete with the city boys?", follow="Follow for Part 9",
  end_line="اگلی قسط میں دیکھیے، کیا گاؤں کا لڑکا، شہر والوں کا مقابلہ کر پائے گا؟",
  caption="احمد کی کہانی — قسط ۸ 🌆 \"میں رونے نہیں، کچھ بننے آیا ہوں!\"\nAhmed ki Kahani — Qist 8: Lahore mein pehla din ❤️\nAhmed's Story, Episode 8: a big city, a tiny hostel room, and the first phone call home.\nPart 9: FSc ki mehnat 👇" + TAGS,
  scenes=[
  (s1, 1, [("narrator", "لاہور! اتنی گاڑیاں، اتنا شور... احمد نے پہلی بار دیکھا تھا۔", "لاہور! اتنی گاڑیاں، اتنا شور، احمد نے پہلی بار دیکھا تھا۔", "Lahore! So many cars, so much noise... Ahmed had never seen this before."),
           ("ahmed", "یا اللہ! یہ شہر ہے یا سمندر؟", None, "Ya Allah! Is this a city or an ocean?"),
           ("narrator", "نہ کوئی جاننے والا، نہ کوئی اپنا۔ بس ایک بیگ، اور ماں باپ کی دعائیں۔", None, "Nobody he knew, no family. Just one bag and his parents' prayers.")]),
  (s2, -1, [("ahmed", "بھائی، یہ ہاسٹل کس طرف ہے؟", None, "Brother, which way is the hostel?"),
            ("friend", "گاؤں سے نئے آئے ہو؟ چلو، میں بھی وہیں رہتا ہوں۔", None, "New from the village? Come on, I live there too."),
            ("ahmed", "بہت شکریہ بھائی! اللہ آپ کو خوش رکھے۔", None, "Thank you so much, brother! May Allah keep you happy.")]),
  (s3, 1, [("narrator", "ایک چھوٹا سا کمرہ، ایک چارپائی، اور ایک پرانا پنکھا۔", None, "One small room, one bed, and one old fan."),
           ("narrator", "نہ ماں کی آواز، نہ کھیتوں کی ہوا۔", None, "No mother's voice, no breeze from the fields."),
           ("ahmed", "چلو جی، آج سے یہی میرا گھر ہے۔", None, "Alright then, from today this is my home.")]),
  (s4, -1, [("friend", "کھانا کھا لو یار، آج پھر دال بنی ہے۔", None, "Eat something, friend. It's lentils again today."),
            ("ahmed", "امی کے پراٹھے تو راستے میں ہی ختم ہو گئے۔", None, "Ammi's parathas finished on the way."),
            ("friend", "شروع میں سب کو گھر یاد آتا ہے، پھر عادت ہو جاتی ہے۔", None, "Everyone misses home at first. Then you get used to it.")]),
  (s5, 1, [("mother", "بیٹا، کھانا کھایا؟ نماز پڑھی؟ دل تو لگ گیا نا؟", None, "Son, did you eat? Did you pray? Do you like it there?"),
           ("ahmed", "جی امی، میں بالکل ٹھیک ہوں۔ آپ فکر نہ کریں۔", None, "Yes, Ammi, I'm perfectly fine. Please don't worry."),
           ("mother", "تمہارے ابو بھی یاد کر رہے ہیں۔ اللہ تمہیں کامیاب کرے۔", None, "Your father misses you too. May Allah make you successful.")]),
  (s6, 1, [("narrator", "فون بند ہوا... تو احمد کی آنکھیں بھیگ گئیں۔", "فون بند ہوا، تو احمد کی آنکھیں بھیگ گئیں۔", "The call ended... and Ahmed's eyes filled with tears."),
           ("ahmed", "نہیں احمد! تم یہاں رونے نہیں، کچھ بننے آئے ہو!", None, "No, Ahmed! You didn't come here to cry. You came to become someone!"),
           ("narrator", "لیکن اصل امتحان تو کل سے شروع ہونا تھا۔", None, "But the real test would begin tomorrow.")]),
  ])
