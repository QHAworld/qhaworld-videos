import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ep08_ahmed import *
from ep08_ahmed import TAGS, phone_scene
def dad_phone(mood="smile"):
    c = courtyard_night(); x, y, h = 594, 1860, 820; u = h / 10.; sh = y - h + u * .95 + u * 1.6
    put(c, "father", x, y, h, mood=mood, pose=[(-1, (x - 1.8 * u, y - 4.6 * u)), (1, (x + 1.15 * u, sh - 1.2 * u))]); phone_at_ear(c, x, y, h); return c
def f1(): return phone_scene(mood="wonder")
def f2(): return dad_phone()
def f3():
    c = bus_stop(); put(c, "ahmed", 594, 1900, 820, wear="ahmed_kameez", mood="smile", pose="open", bag=(150, 90, 50)); return c
def f4():
    c = hospital(); u = put(c, "mother", 330, 1850, 740, pose="hold", mood="smile", look=8); baby(c, 330, 1850 - 5.0 * u, u)
    put(c, "ahmed", 800, 1890, 820, wear="ahmed_kameez", mood="wonder", look=-6); return c
def f5():
    c = hospital(); u = put(c, "ahmed", 470, 1890, 820, wear="ahmed_kameez", pose="hold", mood="smile", look=6); baby(c, 470, 1890 - 5.0 * u, u)
    put(c, "father", 900, 1860, 820, pose="open", look=-8); return c
def f6():
    c = hostel("night"); put(c, "ahmed", 520, 1900, 820, wear="ahmed_casual", pose="hold", mood="smile"); book(c, 520, 1900 - 5.0 * 82, 82); return c
EP = dict(series_ur="احمد کی کہانی", series_en="AHMED'S STORY", slug="ahmed", number=15,
  next_ur="تین سال بعد... ایک اور رحمت!", next_en="Three years later... another blessing!", follow="Follow for Part 16",
  end_line="اگلی قسط میں دیکھیے، تین سال بعد، احمد کے گھر ایک اور رحمت۔",
  caption="احمد کی کہانی — قسط ۱۵ 👶 \"مبارک ہو، اللہ نے تمہیں بیٹا دیا ہے!\"\nAhmed ki Kahani — Qist 15: Bete ki paidaish ❤️\nAhmed's Story, Episode 15: one phone call, a long bus ride home, and the first time Ahmed holds his son.\nPart 16: Beti — rahmat 👇" + TAGS,
  scenes=[
  (f1, 1, [("narrator", "امتحان ختم ہوئے ہی تھے، کہ رات کو فون بجا۔", None, "The exams had just ended when the phone rang at night."),
           ("ahmed", "ابو کا فون؟ اتنی رات کو؟ یا اللہ خیر!", None, "Abu calling? So late at night? Ya Allah, let it be good!")]),
  (f2, -1, [("father", "احمد بیٹا، مبارک ہو! اللہ نے تمہیں بیٹا دیا ہے!", None, "Ahmed, son, congratulations! Allah has given you a son!"),
            ("father", "ماں اور بچہ دونوں ٹھیک ہیں۔ بس جلدی گھر آ جاؤ!", None, "Mother and baby are both well. Just come home quickly!")]),
  (f3, 1, [("narrator", "احمد نے بیگ اٹھایا اور پہلی بس پکڑ لی۔", None, "Ahmed grabbed his bag and caught the first bus."),
           ("ahmed", "آج یہ سفر ختم ہی نہیں ہو رہا! جلدی چلو بھائی!", None, "Today this journey just won't end! Faster, brother!"),
           ("narrator", "سارا راستہ وہ مسکراتا رہا، اور دعائیں پڑھتا رہا۔", None, "All the way he kept smiling and saying prayers.")]),
  (f4, -1, [("mother", "آؤ بیٹا، دیکھو اپنے بیٹے کو! بالکل تم پر گیا ہے۔", None, "Come, son, look at your son! He looks just like you."),
            ("ahmed", "اتنا چھوٹا سا! امی، کیا میں اسے اٹھا سکتا ہوں؟", None, "So tiny! Ammi, can I hold him?"),
            ("mother", "ہاں ہاں، آرام سے۔ سر کو سہارا دو۔", None, "Yes, yes, gently. Support his head.")]),
  (f5, 1, [("narrator", "ابو نے بچے کے کان میں اذان دی، اور سب کی آنکھیں بھر آئیں۔", None, "Abu said the call to prayer in the baby's ear, and everyone's eyes filled with tears."),
           ("ahmed", "میرا بیٹا... اب میں صرف بیٹا نہیں، باپ بھی ہوں۔", "میرا بیٹا، اب میں صرف بیٹا نہیں، باپ بھی ہوں۔", "My son... now I am not just a son, I am a father too."),
           ("father", "اب تمہیں سمجھ آئے گی، ماں باپ کی دعا کیا ہوتی ہے۔", None, "Now you will understand what a parent's prayer means.")]),
  (f6, 1, [("narrator", "چند دن بعد احمد لاہور لوٹا، مگر اس کے حوصلے پہلے سے دگنے تھے۔", None, "A few days later Ahmed returned to Lahore, but his courage was now double."),
           ("ahmed", "بیٹا، تمہارے لیے میں اے سی سی اے ضرور مکمل کروں گا!", None, "My son, for you I will definitely finish ACCA!"),
           ("narrator", "اب ہر صفحے پر ایک ننھا سا چہرہ یاد آتا تھا... اور نیند بھاگ جاتی تھی۔", "اب ہر صفحے پر ایک ننھا سا چہرہ یاد آتا تھا، اور نیند بھاگ جاتی تھی۔", "Now every page reminded him of a tiny face... and sleep would run away.")]),
  ])
