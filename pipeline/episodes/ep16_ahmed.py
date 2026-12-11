import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ep08_ahmed import *
from ep08_ahmed import TAGS
PINK = (252, 214, 226)
def dad_phone(mood="smile"):
    c = courtyard_night(); x, y, h = 594, 1860, 820; u = h / 10.; sh = y - h + u * .95 + u * 1.6
    put(c, "father", x, y, h, mood=mood, pose=[(-1, (x - 1.8 * u, y - 4.6 * u)), (1, (x + 1.15 * u, sh - 1.2 * u))]); phone_at_ear(c, x, y, h); return c
def g1():
    c = hostel("night"); put(c, "ahmed", 520, 1900, 820, wear="ahmed_casual", pose="hold", mood="wonder"); book(c, 520, 1900 - 5.0 * 82, 82); return c
def g2():
    c = interior("day"); put(c, "ahmed", 400, 1890, 820, wear="ahmed_kameez", pose="open", mood="smile", look=8)
    put(c, "kid", 820, 1890, 440, name="son", pose="cheer", mood="smile", look=-8); return c
def g3(): return dad_phone()
def g4():
    c = hospital(); u = put(c, "mother", 330, 1850, 740, pose="hold", mood="smile", look=8); baby(c, 330, 1850 - 5.0 * u, u, col=PINK)
    put(c, "ahmed", 760, 1890, 820, wear="ahmed_kameez", mood="wonder", look=-6)
    put(c, "kid", 1010, 1890, 430, name="son", mood="wonder", look=-10); return c
def g5():
    c = hospital(); u = put(c, "ahmed", 430, 1890, 820, wear="ahmed_kameez", pose="hold", mood="smile", look=6); baby(c, 430, 1890 - 5.0 * u, u, col=PINK)
    put(c, "kid", 160, 1890, 430, name="son", mood="smile", look=8)
    put(c, "father", 880, 1860, 820, pose="open", look=-8); return c
def g6():
    c = hostel("night"); put(c, "ahmed", 520, 1900, 820, wear="ahmed_casual", pose="hold", mood="smile"); paper(c, 520, 1900 - 5.0 * 82, 82); return c
EP = dict(series_ur="احمد کی کہانی", series_en="AHMED'S STORY", slug="ahmed", number=16,
  next_ur="رزلٹ کا دن... کیا خواب پورا ہوگا؟", next_en="Result day... will the dream come true?", follow="Follow for Part 17",
  end_line="اگلی قسط میں دیکھیے، رزلٹ کا دن، اور برسوں کی محنت کا پھل۔",
  caption="احمد کی کہانی — قسط ۱۶ 🌸 \"بیٹیاں رحمت ہوتی ہیں!\"\nAhmed ki Kahani — Qist 16: Beti — rahmat ❤️\nAhmed's Story, Episode 16: three years later, a baby girl brings barkat to the home, while Ahmed fights through his last ACCA papers.\nPart 17: ACCA mukammal 👇" + TAGS,
  scenes=[
  (g1, 1, [("narrator", "تین سال گزر گئے۔ اے سی سی اے کے پیپر ایک ایک کر کے پاس ہو رہے تھے۔", None, "Three years passed. One by one, the ACCA papers were getting passed."),
           ("ahmed", "بس چند پیپر اور... پھر ان شاء اللہ منزل سامنے ہے۔", "بس چند پیپر اور، پھر ان شاء اللہ منزل سامنے ہے۔", "Just a few more papers... then, God willing, the goal is in sight."),
           ("narrator", "دن میں کلاس، رات کو سوال، اور جیب میں ہمیشہ کم پیسے۔", None, "Classes by day, questions by night, and always too little money in his pocket.")]),
  (g2, -1, [("narrator", "ہفتے کے آخر میں گھر آتا، تو ننھا بیٹا دوڑ کر لپٹ جاتا۔", None, "When he came home at the weekend, his little son ran to hug him."),
            ("ahmed", "میرا شیر! آج ابو کے ساتھ کھیلو گے؟", None, "My little lion! Will you play with Abu today?"),
            ("narrator", "مگر رات کو جب سب سو جاتے، احمد پھر کتاب کھول لیتا۔", None, "But at night, when everyone slept, Ahmed opened his book again.")]),
  (g3, 1, [("narrator", "پھر ایک دن، پیپر کی تیاری کے بیچ، ابو کا فون آیا۔", None, "Then one day, in the middle of exam prep, Abu called."),
           ("father", "احمد بیٹا، مبارک ہو! اللہ نے تمہیں بیٹی دی ہے!", None, "Ahmed, son, congratulations! Allah has given you a daughter!"),
           ("father", "گھر میں رحمت آئی ہے۔ ماں اور بچی دونوں ٹھیک ہیں۔", None, "A blessing has come to our home. Mother and baby are both well.")]),
  (g4, -1, [("mother", "دیکھو بیٹا، کتنی پیاری گڑیا ہے! بیٹیاں رحمت ہوتی ہیں۔", None, "Look, son, what a lovely little doll! Daughters are a blessing."),
            ("ahmed", "امی، یہ تو بالکل گلاب کا پھول ہے!", None, "Ammi, she is just like a rose!"),
            ("narrator", "ننھا بھائی حیرت سے اپنی چھوٹی سی بہن کو دیکھ رہا تھا۔", None, "Her little brother stared at his tiny sister in wonder.")]),
  (g5, 1, [("father", "بیٹی والے گھر میں برکت آتی ہے۔ اس کی اچھی پرورش کرنا۔", None, "A home with a daughter is a home with barakah. Raise her well."),
           ("ahmed", "ان شاء اللہ ابو، اسے پڑھاؤں گا، اپنے پاؤں پر کھڑا کروں گا۔", None, "God willing, Abu, I will educate her and help her stand on her own feet.")]),
  (g6, 1, [("narrator", "اب لاہور میں ایک نہیں، دو ننھے چہرے یاد آتے تھے۔", None, "Now in Lahore, not one but two tiny faces filled his mind."),
           ("ahmed", "بس آخری پیپر رہ گئے ہیں... اب رکنا نہیں ہے!", "بس آخری پیپر رہ گئے ہیں، اب رکنا نہیں ہے!", "Only the last papers are left... no stopping now!"),
           ("narrator", "لیکن کیا آخری رزلٹ، احمد کا خواب پورا کرے گا؟", None, "But will the final result make Ahmed's dream come true?")]),
  ])
