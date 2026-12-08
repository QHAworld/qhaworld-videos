import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ep08_ahmed import *
from ep08_ahmed import TAGS, phone_scene
def b1():
    c = office(); put(c, "clerk", 870, 1860, 800, look=-8); desk(c); put(c, "ahmed", 320, 1900, 800, wear="ahmed_casual", mood="sad", look=8, pose="hold"); paper(c, 320, 1900 - 5.0 * 80, 80); return c
def b2():
    c = lahore(); put(c, "ahmed", 360, 1900, 800, wear="ahmed_casual", mood="sad", look=8); put(c, "friend", 830, 1900, 800, pose="open", look=-8); return c
def b3(): return phone_scene(mood="sad")
def b4():
    c = interior("evening"); put(c, "mother", 230, 1840, 740, pose="open", look=8); put(c, "ahmed", 600, 1890, 800, wear="ahmed_kameez", mood="smile", look=6); put(c, "father", 960, 1850, 820, look=-8); return c
def b5():
    c = office(); put(c, "clerk", 870, 1860, 800, look=-8); desk(c); put(c, "ahmed", 320, 1900, 800, wear="ahmed_kameez", look=8, pose="cheer"); return c
def b6():
    c = hostel("night"); put(c, "ahmed", 500, 1900, 820, wear="ahmed_casual", pose="hold"); book(c, 500, 1900 - 5.0 * 82, 82); return c
EP = dict(series_ur="احمد کی کہانی", series_en="AHMED'S STORY", slug="ahmed", number=11,
  next_ur="امی نے فون پر ایسا کیا کہہ دیا؟", next_en="What did Ammi say on the phone?", follow="Follow for Part 12",
  end_line="اگلی قسط میں دیکھیے، امی نے فون پر ایسا کیا کہا، کہ احمد حیران رہ گیا؟",
  caption="احمد کی کہانی — قسط ۱۱ 🎓 \"فیس کی فکر میرا کام ہے، پڑھائی کی فکر تمہارا!\"\nAhmed ki Kahani — Qist 11: ACCA ka faisla ❤️\nAhmed's Story, Episode 11: a fee slip that scared him, and a father who refused to let the dream go.\nPart 12: Maa ka phone 👇" + TAGS,
  scenes=[
  (b1, 1, [("narrator", "احمد نے فیس کی پرچی دیکھی... اور اس کے ہاتھ رک گئے۔", "احمد نے فیس کی پرچی دیکھی، اور اس کے ہاتھ رک گئے۔", "Ahmed looked at the fee slip... and his hands froze."),
           ("ahmed", "اتنی زیادہ فیس؟ سر، کیا کچھ وقت مل سکتا ہے؟", None, "Such a big fee? Sir, can I have some time?"),
           ("clerk", "وقت کم ہے بیٹا، داخلے جلد بند ہو جائیں گے۔", None, "Time is short, son. Admissions will close soon.")]),
  (b2, -1, [("ahmed", "ابو پہلے ہی میرے لیے اتنا کر چکے ہیں۔ اب کیسے مانگوں؟", None, "Abu has already done so much for me. How can I ask again?"),
            ("friend", "بات تو کرو یار! ماں باپ کا دل بہت بڑا ہوتا ہے۔", None, "Just talk to him! Parents have very big hearts.")]),
  (b3, 1, [("ahmed", "ابو، فیس بہت زیادہ ہے۔ میں کچھ اور کر لیتا ہوں۔", None, "Abu, the fee is too high. I'll do something else."),
           ("father", "بیٹا، مجھے فیس نہیں، اپنا خواب بتاؤ۔", None, "Son, don't tell me the fee. Tell me your dream."),
           ("ahmed", "ابو، میرا خواب تو اے سی سی اے ہی ہے۔", None, "Abu, my dream is still ACCA.")]),
  (b4, -1, [("father", "تو پھر فیس کی فکر میرا کام ہے، پڑھائی کی فکر تمہارا!", None, "Then worrying about the fee is my job. Studying is yours!"),
            ("mother", "ہم کم میں گزارا کر لیں گے، مگر تمہارا خواب نہیں رکے گا۔", None, "We'll manage with less, but your dream will not stop."),
            ("father", "بس ایک وعدہ کرو، بیچ راستے میں ہمت نہیں ہارو گے۔", None, "Just promise me one thing: you won't give up halfway."),
            ("ahmed", "وعدہ ہے ابو!", None, "I promise, Abu!")]),
  (b5, 1, [("clerk", "مبارک ہو احمد! تمہارا داخلہ ہو گیا۔", None, "Congratulations, Ahmed! You've got admission."),
           ("ahmed", "الحمدللہ! بہت شکریہ سر!", None, "Alhamdulillah! Thank you so much, sir!"),
           ("narrator", "اس رسید پر صرف رقم نہیں، ایک باپ کی محنت لکھی تھی۔", None, "That receipt didn't just show an amount. It showed a father's hard work.")]),
  (b6, 1, [("narrator", "موٹی کتابیں، مشکل انگریزی، مگر دل میں ایک ہی وعدہ۔", None, "Thick books, difficult English, but one promise in his heart."),
           ("ahmed", "ابو سے وعدہ کیا ہے، پیچھے نہیں ہٹوں گا!", None, "I promised Abu. I won't back down!"),
           ("narrator", "تین مہینے گزرے... اور پھر ایک دن، امی کا فون آیا۔", "تین مہینے گزرے، اور پھر ایک دن، امی کا فون آیا۔", "Three months passed... and then one day, Ammi called.")]),
  ])
